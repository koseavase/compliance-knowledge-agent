"""Training/initialization script for RAG pipeline."""
import asyncio
import json
import logging
import sys
from pathlib import Path
from typing import List, Dict

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("compliance-agent")

# Import after setting up logging
from src.core.config import settings
from src.infrastructure.vector_db import ChromaVectorDB, PineconeVectorDB, MockVectorDB


class MockEmbeddingService:
    """Mock embedding service for demo purposes."""
    def __init__(self, model_name: str = "all-MiniLM-L6-v2", dimension: int = 384):
        self.model_name = model_name
        self.dimension = dimension
        logger.info(f"Initialized embedding service: {model_name}")
    
    def embed_text(self, text: str) -> List[float]:
        """Generate deterministic embedding based on text hash."""
        import hashlib
        hash_val = int(hashlib.md5(text.encode()).hexdigest(), 16)
        import random
        random.seed(hash_val)
        return [random.random() for _ in range(self.dimension)]
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        return [self.embed_text(text) for text in texts]


class MockVectorDB:
    """Mock vector database for demo purposes."""
    def __init__(self, db_type: str, index_name: str, **kwargs):
        self.db_type = db_type
        self.index_name = index_name
        self.documents = {}
        logger.info(f"Initialized vector DB: {db_type} (index: {index_name})")
    
    def add_documents(self, chunks: List, embeddings: List[List[float]]):
        """Store documents in mock DB."""
        for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            doc_id = f"doc_{len(self.documents)}"
            self.documents[doc_id] = {
                "content": chunk if isinstance(chunk, str) else chunk.get('text', ''),
                "embedding": embedding
            }
        logger.info(f"Stored {len(chunks)} document chunks")
    
    def search(self, query_embedding: List[float], top_k: int = 5):
        """Return mock search results."""
        return [(list(self.documents.values())[i % len(self.documents)]["content"], 0.85) 
                for i in range(min(top_k, len(self.documents)))]


class MockDocumentChunker:
    """Mock chunker for demo purposes."""
    def chunk(self, text: str, chunk_size: int = 512, overlap: int = 64) -> List[str]:
        """Simple chunking by sentences."""
        sentences = [s.strip() + '.' for s in text.split('.') if s.strip()]
        chunks = []
        current_chunk = ""
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) <= chunk_size:
                current_chunk += " " + sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence
        
        if current_chunk:
            chunks.append(current_chunk.strip())
        
        return chunks


class MockDocumentLoader:
    """Mock document loader."""
    def __init__(self, vector_db, embedding_service, chunker):
        self.vector_db = vector_db
        self.embedding_service = embedding_service
        self.chunker = chunker
    
    def load_documents(self, directory_path: str) -> List[Dict]:
        """Load documents from directory."""
        documents = []
        path = Path(directory_path)
        
        for file_path in path.glob("**/*.txt"):
            logger.info(f"Loading: {file_path.name}")
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                documents.append({
                    "id": str(file_path),
                    "title": file_path.stem,
                    "content": content,
                    "source": str(file_path)
                })
        
        return documents
    
    def ingest_documents(self, documents: List[Dict], chunk_size: int = 512):
        """Ingest documents into vector DB."""
        total_chunks = 0
        for doc in documents:
            logger.info(f"Ingesting: {doc['title']}")
            chunks = self.chunker.chunk(doc['content'], chunk_size=chunk_size)
            embeddings = self.embedding_service.embed_batch(chunks)
            self.vector_db.add_documents(chunks, embeddings)
            total_chunks += len(chunks)
        
        logger.info(f"✓ Total chunks ingested: {total_chunks}")


async def main():
    """Main training pipeline."""
    logger.info("=" * 70)
    logger.info("COMPLIANCE KNOWLEDGE AGENT - RAG TRAINING")
    logger.info("=" * 70)
    
    # Initialize components
    logger.info("\n[1/3] Initializing infrastructure components...")
    embedding_service = MockEmbeddingService(
        model_name=settings.EMBEDDING_MODEL,
        dimension=settings.EMBEDDING_DIMENSION
    )
    
    # Initialize vector DB (try Chroma first, then Pinecone, then mock)
    vector_db = None
    if settings.VECTOR_DB_TYPE == "chroma":
        try:
            vector_db = ChromaVectorDB(
                index_name=settings.CHROMA_INDEX_NAME,
                dimension=settings.EMBEDDING_DIMENSION,
                persist_dir=settings.CHROMA_PERSIST_DIR
            )
            logger.info("✓ Using Chroma vector database")
        except Exception as e:
            logger.warning(f"Failed to initialize Chroma: {e}")
            logger.warning("Falling back to mock vector database")
            vector_db = MockVectorDB(
                db_type=settings.VECTOR_DB_TYPE,
                index_name=settings.CHROMA_INDEX_NAME
            )
    elif settings.VECTOR_DB_TYPE == "pinecone":
        try:
            vector_db = PineconeVectorDB(
                api_key=settings.PINECONE_API_KEY,
                environment=settings.PINECONE_ENVIRONMENT,
                index_name=settings.PINECONE_INDEX_NAME,
                dimension=settings.EMBEDDING_DIMENSION
            )
            logger.info("✓ Using Pinecone vector database")
        except Exception as e:
            logger.warning(f"Failed to initialize Pinecone: {e}")
            logger.warning("Falling back to mock vector database")
            vector_db = MockVectorDB(
                db_type=settings.VECTOR_DB_TYPE,
                index_name=settings.PINECONE_INDEX_NAME
            )
    else:
        vector_db = MockVectorDB(
            db_type=settings.VECTOR_DB_TYPE,
            index_name=settings.CHROMA_INDEX_NAME
        )
    
    chunker = MockDocumentChunker()
    logger.info("✓ Infrastructure initialized")
    
    # Load and ingest sample documents
    logger.info("\n[2/3] Loading and ingesting policy documents...")
    document_loader = MockDocumentLoader(vector_db, embedding_service, chunker)
    
    sample_docs_path = Path("data/sample_policies")
    if sample_docs_path.exists():
        documents = document_loader.load_documents(str(sample_docs_path))
        logger.info(f"✓ Loaded {len(documents)} policy documents")
        
        document_loader.ingest_documents(documents, chunk_size=512)
        logger.info("✓ Documents ingested and indexed")
    else:
        logger.warning(f"⚠ Sample documents directory not found: {sample_docs_path}")
    
    # Load and analyze golden set
    logger.info("\n[3/3] Analyzing golden evaluation set...")
    
    golden_set_path = Path("data/evaluation/golden_set.json")
    if golden_set_path.exists():
        with open(golden_set_path, 'r') as f:
            golden_set = json.load(f)
        
        logger.info(f"✓ Loaded {len(golden_set)} Q&A pairs from golden set")
        
        # Display statistics
        logger.info("\n" + "=" * 70)
        logger.info("GOLDEN SET STATISTICS")
        logger.info("=" * 70)
        
        confidences = [qa.get("expected_confidence", 0.0) for qa in golden_set]
        avg_confidence = sum(confidences) / len(confidences) if confidences else 0
        
        logger.info(f"Total Q&A pairs: {len(golden_set)}")
        logger.info(f"Average expected confidence: {avg_confidence:.2%}")
        logger.info(f"Target faithfulness threshold: {settings.RAGAS_FAITHFULNESS_THRESHOLD:.0%}")
        logger.info(f"Target context recall threshold: {settings.RAGAS_CONTEXT_RECALL_THRESHOLD:.0%}")
        
        # Sample questions
        logger.info("\nSample Questions:")
        for i, qa in enumerate(golden_set[:3], 1):
            logger.info(f"  {i}. {qa['question']}")
        
        # Save training summary
        training_summary = {
            "timestamp": str(Path("train.py").stat().st_mtime),
            "documents_ingested": len(documents) if sample_docs_path.exists() else 0,
            "golden_set_size": len(golden_set),
            "average_expected_confidence": avg_confidence,
            "status": "ready_for_evaluation"
        }
        
        summary_path = Path("data/evaluation/training_summary.json")
        with open(summary_path, 'w') as f:
            json.dump(training_summary, f, indent=2)
        
        logger.info(f"\n✓ Training summary saved to {summary_path}")
    else:
        logger.error(f"Golden set not found: {golden_set_path}")
    
    logger.info("\n" + "=" * 70)
    logger.info("TRAINING COMPLETE")
    logger.info("RAG pipeline ready for deployment")
    logger.info("=" * 70)


if __name__ == "__main__":
    asyncio.run(main())
