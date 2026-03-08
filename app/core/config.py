from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Multi-Tenant RAG AI"
    GEMINI_API_KEY: str
    PINECONE_API_KEY: str
    PINECONE_INDEX_NAME: str = "business-vault"
    ENVIRONMENT : str = "development"  # or "production"

    class Config:
        env_file = ".env"

settings = Settings()