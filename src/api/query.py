"""Query API endpoints."""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from src.core.logger import logger
from src.core.security import generate_query_id
from src.core.config import settings
from src.infrastructure.embeddings import EmbeddingService
from src.infrastructure.vector_db import ChromaVectorDB, PineconeVectorDB, MockVectorDB
from src.infrastructure.gemini_client import GeminiClient
from src.rag.reranker import Reranker

router = APIRouter()

class QueryRequest(BaseModel):
    """Query request model."""
    question: str
    jurisdiction: Optional[str] = "US"
    context_type: Optional[str] = "policy"  # policy, regulation, audit

class QueryResponse(BaseModel):
    """Query response model."""
    query_id: str
    question: str
    answer: str
    citations: list
    confidence_score: float
    approval_status: str  # pending, approved, rejected
    source_documents: list

# Initialize RAG components
_embedding_service = EmbeddingService(settings.EMBEDDING_MODEL, settings.EMBEDDING_DIMENSION)

# Initialize vector DB based on configuration
try:
    if settings.VECTOR_DB_TYPE == "chroma":
        _vector_db = ChromaVectorDB(
            index_name=settings.CHROMA_INDEX_NAME,
            dimension=settings.EMBEDDING_DIMENSION,
            persist_dir=settings.CHROMA_PERSIST_DIR
        )
        logger.info("✓ Using Chroma vector database")
    elif settings.VECTOR_DB_TYPE == "pinecone":
        _vector_db = PineconeVectorDB(
            api_key=settings.PINECONE_API_KEY,
            environment=settings.PINECONE_ENVIRONMENT,
            index_name=settings.PINECONE_INDEX_NAME,
            dimension=settings.EMBEDDING_DIMENSION
        )
        logger.info("✓ Using Pinecone vector database")
    else:
        # Fallback to mock DB
        _vector_db = MockVectorDB(settings.VECTOR_DB_TYPE, settings.CHROMA_INDEX_NAME)
        logger.info("✓ Using mock vector database")
except Exception as e:
    logger.warning(f"Failed to initialize vector DB: {e}. Falling back to mock DB.")
    _vector_db = MockVectorDB(settings.VECTOR_DB_TYPE, settings.CHROMA_INDEX_NAME)

_gemini_client = GeminiClient(settings.GEMINI_API_KEY, settings.GEMINI_MODEL)
_reranker = Reranker()

@router.post("/query", response_model=QueryResponse)
async def query_policy(request: QueryRequest):
    """
    Query the compliance knowledge base.
    
    Returns answer with citations and confidence score.
    Requires human approval if confidence < threshold.
    """
    try:
        query_id = generate_query_id()
        logger.info(f"Processing query {query_id}: {request.question}")
        
        # Step 1: Embed query
        query_embedding = _embedding_service.embed_text(request.question)
        logger.info("✓ Query embedded")
        
        # Step 2: Retrieve relevant documents
        retrieved_docs = _vector_db.search(query_embedding, top_k=5)
        logger.info(f"✓ Retrieved {len(retrieved_docs)} documents")
        
        if not retrieved_docs:
            retrieved_docs = [("No relevant policies found in database. Please load policy documents.", 0.3)]
        
        # Step 3: Rerank results
        reranked_docs = _reranker.rerank(request.question, retrieved_docs, top_k=3)
        logger.info(f"✓ Reranked {len(reranked_docs)} documents")
        
        # Step 4: Prepare context for answer generation
        context = "\n\n".join([doc[0] for doc in reranked_docs])
        
        # Step 5: Generate answer with Gemini
        result = _gemini_client.generate_with_citations(context, request.question)
        logger.info("✓ Answer generated with citations")
        
        # Step 6: Calculate confidence score
        confidence_score = (sum(doc[1] for doc in reranked_docs) / len(reranked_docs)) if reranked_docs else 0.5
        
        # Determine approval status based on confidence threshold
        if confidence_score >= settings.CONFIDENCE_THRESHOLD:
            approval_status = "approved"
        else:
            approval_status = "pending"
        
        logger.info(f"✓ Query processed. Confidence: {confidence_score:.2f}. Status: {approval_status}")
        
        return QueryResponse(
            query_id=query_id,
            question=request.question,
            answer=result["answer"],
            citations=result["citations"],
            confidence_score=confidence_score,
            approval_status=approval_status,
            source_documents=[doc[0][:100] + "..." for doc in reranked_docs]
        )
    except Exception as e:
        logger.error(f"Query processing failed: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/query/{query_id}")
async def get_query(query_id: str):
    """Retrieve query result by ID."""
    logger.info(f"Retrieving query: {query_id}")
    return {
        "query_id": query_id,
        "status": "completed",
        "note": "Query retrieval from persistent storage coming soon"
    }
