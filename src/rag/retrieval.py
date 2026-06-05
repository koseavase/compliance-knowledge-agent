"""RAG retrieval pipeline."""
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)

class RAGPipeline:
    """Complete RAG retrieval and generation pipeline."""
    
    def __init__(self, embedding_service, vector_db, reranker, gemini_client):
        """Initialize RAG pipeline."""
        self.embedding_service = embedding_service
        self.vector_db = vector_db
        self.reranker = reranker
        self.gemini_client = gemini_client
    
    async def query(self, question: str, top_k: int = 5) -> Dict:
        """
        Execute full RAG pipeline.
        
        Steps:
        1. Embed query
        2. Retrieve similar documents
        3. Rerank by relevance
        4. Generate answer with citations
        5. Calculate confidence score
        """
        try:
            # Step 1: Embed query
            logger.info(f"Embedding query: {question}")
            query_embedding = self.embedding_service.embed_text(question)
            
            # Step 2: Retrieve documents
            logger.info("Retrieving relevant documents...")
            retrieved_docs = self.vector_db.search(query_embedding, top_k=top_k*2)
            
            # Step 3: Rerank
            logger.info("Reranking retrieved documents...")
            reranked_docs = self.reranker.rerank(question, retrieved_docs, top_k=top_k)
            
            # Step 4 & 5: Generate answer with citations
            logger.info("Generating answer with citations...")
            context = "\n".join([doc[0] for doc in reranked_docs])
            result = self.gemini_client.generate_with_citations(context, question)
            
            return {
                "answer": result.get("answer", ""),
                "citations": result.get("citations", []),
                "confidence_score": self._calculate_confidence(reranked_docs),
                "source_documents": [doc[0] for doc in reranked_docs]
            }
        except Exception as e:
            logger.error(f"RAG pipeline failed: {str(e)}")
            raise
    
    def _calculate_confidence(self, reranked_docs: List) -> float:
        """Calculate confidence score from reranked documents."""
        if not reranked_docs:
            return 0.0
        
        # Average of top documents' scores
        scores = [doc[1] for doc in reranked_docs[:3]]
        return sum(scores) / len(scores) if scores else 0.0
