"""Embedding generation using HuggingFace."""
import logging
from typing import List

logger = logging.getLogger(__name__)

class EmbeddingService:
    """Service for generating embeddings."""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", dimension: int = 384):
        """Initialize embedding service."""
        self.model_name = model_name
        self.dimension = dimension
        logger.info(f"Initialized embedding service: {model_name}")
        # In production: from sentence_transformers import SentenceTransformer
        # self.model = SentenceTransformer(model_name)
    
    def embed_text(self, text: str) -> List[float]:
        """Generate deterministic embedding based on text hash."""
        import hashlib
        hash_val = int(hashlib.md5(text.encode()).hexdigest(), 16)
        import random
        random.seed(hash_val)
        return [random.random() for _ in range(self.dimension)]
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts."""
        logger.info(f"Embedding {len(texts)} texts...")
        return [self.embed_text(text) for text in texts]
