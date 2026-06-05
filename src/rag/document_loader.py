"""Document loading and ingestion."""
import logging
import json
from typing import List, Dict
from pathlib import Path

logger = logging.getLogger(__name__)

class DocumentLoader:
    """Load and ingest documents into vector DB."""
    
    def __init__(self, vector_db, embedding_service, chunker):
        """Initialize document loader."""
        self.vector_db = vector_db
        self.embedding_service = embedding_service
        self.chunker = chunker
    
    def load_documents(self, directory_path: str) -> List[Dict]:
        """Load documents from directory."""
        documents = []
        path = Path(directory_path)
        
        for file_path in path.glob("**/*.txt"):
            logger.info(f"Loading document: {file_path}")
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
        for doc in documents:
            logger.info(f"Ingesting document: {doc['title']}")
            
            # Chunk document
            chunks = self.chunker.chunk(doc['content'], chunk_size=chunk_size)
            
            # Embed chunks
            embeddings = self.embedding_service.embed_batch(
                [chunk if isinstance(chunk, str) else chunk.get('text', '') for chunk in chunks]
            )
            
            # Store in vector DB
            self.vector_db.add_documents(chunks, embeddings)
            logger.info(f"Ingested {len(chunks)} chunks from {doc['title']}")
