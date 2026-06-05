"""Application configuration and settings."""
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    """Application settings."""
    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"
    
    # Gemini
    GEMINI_API_KEY: str
    GEMINI_MODEL: str = "gemini-pro"
    
    # Vector DB
    VECTOR_DB_TYPE: str = "chroma"  # chroma, pinecone, weaviate
    CHROMA_PERSIST_DIR: str = "./chroma_db"
    CHROMA_INDEX_NAME: str = "compliance-policies"
    PINECONE_API_KEY: str = ""
    PINECONE_ENVIRONMENT: str = "us-east1-gcp"
    PINECONE_INDEX_NAME: str = "compliance-policies"
    
    # Embeddings
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    
    # Trust Architecture
    APPROVAL_THRESHOLD: float = 0.75
    CONFIDENCE_THRESHOLD: float = 0.80
    ENABLE_HUMAN_APPROVAL: bool = True
    
    # RAGAS Evaluation
    RAGAS_BATCH_SIZE: int = 10
    RAGAS_FAITHFULNESS_THRESHOLD: float = 0.90
    RAGAS_CONTEXT_RECALL_THRESHOLD: float = 0.85
    
    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings():
    """Get cached settings instance."""
    return Settings()

settings = get_settings()
