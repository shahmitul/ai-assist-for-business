import tempfile
from pathlib import Path

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

from app.services.ai_service import get_ai_service, LLMProvider
from app.services.storage_service import VectorStorageService
from app.core.security import get_current_user_id  # Mock for tenant isolation

router = APIRouter()

@router.post("/process")
async def upload_document(
    file: UploadFile = File(...),
    user_id: str = Depends(get_current_user_id),
    ai: LLMProvider = Depends(get_ai_service),
    vector_db: VectorStorageService = Depends(VectorStorageService)
):
    # 1. Validate file type
    ext = file.filename.split(".")[-1].lower()
    if ext not in ["pdf", "csv", "xlsx"]:
        raise HTTPException(status_code=400, detail="Unsupported file format")
    # 2. Read and parse file
    content = await file.read()
    raw_text = None
    if ext == "pdf":
        # Save to a temporary file for PyPDFLoader
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(content)
            tmp_path = tmp.name
        loader = PyPDFLoader(tmp_path)
        pages = loader.load()
        raw_text = "\n".join([page.page_content for page in pages])
        # Clean up temp file
        Path(tmp_path).unlink(missing_ok=True)
    else:
        # Fallback: decode as text (for csv, xlsx, etc. you may want custom logic)
        raw_text = content.decode('utf-8')

    # 3. Chunk text using langchain's RecursiveCharacterTextSplitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,      # You can tune this
        chunk_overlap=50     # You can tune this
    )
    text_chunks = splitter.split_text(raw_text)
    # 4. Generate embeddings for each chunk
    embeddings = await ai.get_embeddings(text_chunks)

    # 5. Batch upserts to avoid payload size errors
    BATCH_SIZE = 50  # Tune as needed for Pinecone limits
    for i in range(0, len(embeddings), BATCH_SIZE):
        batch_vectors = embeddings[i:i+BATCH_SIZE]
        batch_metadata = text_chunks[i:i+BATCH_SIZE]
        await vector_db.upsert(
            user_id=user_id,
            vectors=batch_vectors,
            metadata=batch_metadata
        )

    return {"message": f"Successfully indexed {len(text_chunks)} sections for tenant {user_id}"}