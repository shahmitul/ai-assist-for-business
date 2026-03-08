
from abc import ABC, abstractmethod
from app.core.config import settings
# from langchain_gemini import GoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_ollama import OllamaLLM, OllamaEmbeddings

class LLMProvider(ABC):
    @abstractmethod
    async def generate_answer(self, question: str, context: str) -> str:
        pass

    @abstractmethod
    async def get_embeddings(self, texts: list[str]) -> list[list[float]]:
        pass

class GeminiProvider(LLMProvider):
    def __init__(self):
        self.llm = GoogleGenerativeAI(
            model="gemini-1.5-pro",
            google_api_key=settings.GEMINI_API_KEY
        )
        self.embedder = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=settings.GEMINI_API_KEY
        )

    async def generate_answer(self, question: str, context: str) -> str:
        prompt = f"Context: {context}\n\nQuestion: {question}"
        return self.llm(prompt)

    async def get_embeddings(self, texts: list[str]):
        return self.embedder.embed_documents(texts)

class OllamaProvider(LLMProvider):
    def __init__(self):
        self.llm = OllamaLLM(model="llama3")
        self.embedder = OllamaEmbeddings(model="nomic-embed-text")

    async def generate_answer(self, question: str, context: str) -> str:
        prompt = f"Context: {context}\n\nQuestion: {question}"
        return self.llm.invoke(prompt)

    async def get_embeddings(self, texts: list[str]):
        return self.embedder.embed_documents(texts)

# The Factory Method
def get_ai_service() -> LLMProvider:
    if settings.ENVIRONMENT == "development":
        return OllamaProvider()
    return GeminiProvider()