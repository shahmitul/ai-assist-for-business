from pinecone import Pinecone
from app.core.config import settings
import uuid

class VectorStorageService:
    def __init__(self):
        # Initialize the Pinecone client
        is_local = settings.ENVIRONMENT == "development"
        local_host = "http://localhost:5080"
        if is_local:
            # Point to the local Docker container
            self.pc = Pinecone(
                api_key="pclocal", # Any string works for local
            )
        else:
            self.pc = Pinecone(api_key=settings.PINECONE_API_KEY)
        self.index = self.pc.Index(settings.PINECONE_INDEX_NAME, host=local_host)

    async def upsert(self, user_id: str, vectors: list, metadata: list):
        """
        Stores embeddings in Pinecone.
        :param user_id: Used as the Namespace for data isolation.
        :param vectors: List of embedding lists from Gemini.
        :param metadata: List of original text chunks.
        """
        records = []
        for i, (vec, text) in enumerate(zip(vectors, metadata)):
            records.append({
                "id": str(uuid.uuid4()), # Unique ID for the record
                "values": vec,
                "metadata": {"text": text}
            })

        # Upsert in batches of 100 for stability
        self.index.upsert(vectors=records, namespace=user_id)

    async def query(self, user_id: str, vector: list, top_k: int = 5):
        """
        Searches ONLY within the user's specific namespace.
        """
        response = self.index.query(
            namespace=user_id,
            vector=vector,
            top_k=top_k,
            similarity_metric="cosine",
            threshold=0.5,
            include_metadata=True
        )
        # Extract the text from metadata
        return [match['metadata']['text'] for match in response['matches']]