"""Vector DB integration."""
import logging
from typing import List, Tuple
import chromadb

logger = logging.getLogger(__name__)

class ChromaVectorDB:
    """Chroma vector database integration (local, no external dependencies)."""
    
    def __init__(self, index_name: str, dimension: int = 384, persist_dir: str = "./chroma_db"):
        """Initialize Chroma vector DB.
        
        Args:
            index_name: Collection name
            dimension: Vector dimension (for validation, Chroma infers from data)
            persist_dir: Directory to persist embeddings
        """
        self.index_name = index_name
        self.dimension = dimension
        self.persist_dir = persist_dir
        self.doc_count = 0
        
        try:
            # Initialize Chroma client with new API (v0.4+)
            self.client = chromadb.PersistentClient(path=persist_dir)
            
            # Get or create collection
            self.collection = self.client.get_or_create_collection(
                name=index_name,
                metadata={"hnsw:space": "cosine"}
            )
            logger.info(f"Chroma initialized: collection '{index_name}' (persist_dir: {persist_dir})")
        except Exception as e:
            logger.error(f"Failed to initialize Chroma: {e}")
            raise
    
    def add_documents(self, chunks: List, embeddings: List[List[float]]):
        """Store documents in Chroma.
        
        Args:
            chunks: List of text chunks
            embeddings: List of embedding vectors
        """
        try:
            ids = []
            documents = []
            metadatas = []
            
            for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
                doc_id = f"doc_{self.doc_count + i}"
                content = chunk if isinstance(chunk, str) else chunk.get('text', '')
                
                ids.append(doc_id)
                documents.append(content)
                metadatas.append({"source": "policy"})
            
            # Upsert documents with embeddings
            self.collection.upsert(
                ids=ids,
                embeddings=embeddings,
                documents=documents,
                metadatas=metadatas
            )
            
            self.doc_count += len(chunks)
            logger.info(f"Stored {len(chunks)} document chunks in Chroma (total: {self.doc_count})")
        except Exception as e:
            logger.error(f"Error adding documents to Chroma: {e}")
            raise
    
    def search(self, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
        """Search Chroma for similar documents.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of top results to return
            
        Returns:
            List of (content, score) tuples
        """
        try:
            # Query Chroma
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k
            )
            
            retrieved_docs = []
            if results and results['documents'] and len(results['documents']) > 0:
                documents = results['documents'][0]
                distances = results['distances'][0] if results.get('distances') else []
                
                for doc, distance in zip(documents, distances):
                    # Convert distance to similarity score (cosine distance to similarity)
                    # Chroma returns distances, we convert to similarity (1 - distance for cosine)
                    score = 1 - distance if distance is not None else 0.5
                    retrieved_docs.append((doc, score))
            
            logger.info(f"Retrieved {len(retrieved_docs)} documents from Chroma")
            return retrieved_docs
        except Exception as e:
            logger.error(f"Error searching Chroma: {e}")
            return []
    
    def persist(self):
        """Persist collection to disk."""
        try:
            # PersistentClient automatically persists
            logger.info("Chroma data persisted to disk")
        except Exception as e:
            logger.warning(f"Error persisting Chroma: {e}")


class PineconeVectorDB:
    """Pinecone vector database integration."""
    
    def __init__(self, api_key: str, environment: str, index_name: str, dimension: int = 384):
        """Initialize Pinecone vector DB.
        
        Args:
            api_key: Pinecone API key
            environment: Pinecone environment (e.g., 'us-east1-gcp')
            index_name: Index name
            dimension: Vector dimension (default: 384)
        """
        from pinecone import Pinecone
        
        self.api_key = api_key
        self.environment = environment
        self.index_name = index_name
        self.dimension = dimension
        self.doc_map = {}  # Map doc_id to content for retrieval
        
        try:
            # Initialize Pinecone with SSL verification disabled (for dev environments)
            import ssl
            ssl._create_default_https_context = ssl._create_unverified_context
            
            self.pc = Pinecone(api_key=api_key)
            logger.info(f"Pinecone initialized with API key")
            
            # Get or create index
            self._ensure_index_exists()
            self.index = self.pc.Index(index_name)
            logger.info(f"Connected to Pinecone index: {index_name}")
        except Exception as e:
            logger.error(f"Failed to initialize Pinecone: {e}")
            raise
    
    def _ensure_index_exists(self):
        """Create index if it doesn't exist."""
        try:
            # List existing indexes
            existing_indexes = [idx.name for idx in self.pc.list_indexes()]
            
            if self.index_name not in existing_indexes:
                logger.info(f"Creating new index: {self.index_name}")
                self.pc.create_index(
                    name=self.index_name,
                    dimension=self.dimension,
                    metric="cosine"
                )
                logger.info(f"Index created: {self.index_name}")
            else:
                logger.info(f"Index already exists: {self.index_name}")
        except Exception as e:
            logger.error(f"Error ensuring index exists: {e}")
            raise
    
    def add_documents(self, chunks: List, embeddings: List[List[float]]):
        """Store documents in Pinecone.
        
        Args:
            chunks: List of text chunks
            embeddings: List of embedding vectors
        """
        try:
            vectors_to_upsert = []
            
            for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
                doc_id = f"doc_{len(self.doc_map)}"
                content = chunk if isinstance(chunk, str) else chunk.get('text', '')
                
                # Store mapping for retrieval
                self.doc_map[doc_id] = content
                
                # Prepare vector for Pinecone
                vectors_to_upsert.append({
                    "id": doc_id,
                    "values": embedding,
                    "metadata": {
                        "content": content[:1000]  # Limit metadata size
                    }
                })
            
            # Upsert vectors in batches
            batch_size = 100
            for i in range(0, len(vectors_to_upsert), batch_size):
                batch = vectors_to_upsert[i:i + batch_size]
                self.index.upsert(vectors=batch)
            
            logger.info(f"Stored {len(chunks)} document chunks in Pinecone")
        except Exception as e:
            logger.error(f"Error adding documents to Pinecone: {e}")
            raise
    
    def search(self, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
        """Search Pinecone for similar documents.
        
        Args:
            query_embedding: Query embedding vector
            top_k: Number of top results to return
            
        Returns:
            List of (content, score) tuples
        """
        try:
            # Query Pinecone
            results = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                include_metadata=True
            )
            
            retrieved_docs = []
            for match in results['matches']:
                doc_id = match['id']
                score = match['score']
                
                # Get content from map (fallback to metadata)
                if doc_id in self.doc_map:
                    content = self.doc_map[doc_id]
                else:
                    content = match['metadata'].get('content', '')
                
                retrieved_docs.append((content, score))
            
            logger.info(f"Retrieved {len(retrieved_docs)} documents from Pinecone")
            return retrieved_docs
        except Exception as e:
            logger.error(f"Error searching Pinecone: {e}")
            return []


class MockVectorDB:
    """Mock vector database for fallback/demo purposes."""
    
    def __init__(self, db_type: str, index_name: str, **kwargs):
        """Initialize mock vector DB."""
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
    
    def search(self, query_embedding: List[float], top_k: int = 5) -> List[Tuple[str, float]]:
        """Return mock search results."""
        if not self.documents:
            logger.warning("No documents in vector DB")
            return []
        
        docs_list = list(self.documents.values())
        results = [(docs_list[i % len(docs_list)]["content"], 0.85) 
                   for i in range(min(top_k, len(docs_list)))]
        return results


class VectorDBManager:
    """Manage vector database connections and operations."""
    
    def __init__(self, db_type: str, config: dict):
        """Initialize vector DB manager."""
        self.db_type = db_type
        self.config = config
        self.client = None
        
    def connect(self):
        """Establish connection to vector DB."""
        if self.db_type == "pinecone":
            self._connect_pinecone()
        elif self.db_type == "weaviate":
            self._connect_weaviate()
        else:
            raise ValueError(f"Unsupported vector DB: {self.db_type}")
    
    def _connect_pinecone(self):
        """Connect to Pinecone."""
        # TODO: Implement Pinecone connection
        logger.info("Connecting to Pinecone...")
    
    def _connect_weaviate(self):
        """Connect to Weaviate."""
        # TODO: Implement Weaviate connection
        logger.info("Connecting to Weaviate...")
    
    def add_documents(self, documents: list, embeddings: list):
        """Add documents to vector DB."""
        # TODO: Implement document insertion
        pass
    
    def search(self, query_embedding: list, top_k: int = 10):
        """Search vector DB for similar documents."""
        # TODO: Implement similarity search
        return []
