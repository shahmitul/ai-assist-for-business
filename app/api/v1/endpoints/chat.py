from fastapi import APIRouter, Depends
from pydantic import BaseModel
from app.services.ai_service import get_ai_service, LLMProvider
from app.services.storage_service import VectorStorageService
from app.core.security import get_current_user_id

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/query")
async def chat_with_docs(
    request: ChatRequest,
    user_id: str = Depends(get_current_user_id),
    ai: LLMProvider = Depends(get_ai_service),
    vector_db: VectorStorageService = Depends(VectorStorageService)
):
    # 1. Convert user query to embedding
    query_vector = await ai.get_embeddings([request.query])
    # 2. Retrieve relevant context ONLY from the user's namespace
    context_chunks = await vector_db.query(
        user_id=user_id, 
        vector=query_vector[0], 
        top_k=5,
        
    )

    # 3. Use Gemini to generate an answer based on retrieved context
    answer = await ai.generate_answer(
        question=request.query, 
        context="\n".join(context_chunks)
    )

    return {
        "answer": answer,
        "sources": context_chunks[:2] # Return snippets for transparency
    }