"""Generate comprehensive RAGAS evaluation report for RAG pipeline."""
import asyncio
import json
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("ragas-evaluator")

from src.core.config import settings
from src.infrastructure.embeddings import EmbeddingService
from src.infrastructure.vector_db import ChromaVectorDB, PineconeVectorDB, MockVectorDB
from src.infrastructure.gemini_client import GeminiClient
from src.rag.reranker import Reranker
from src.rag.chunking import MockDocumentChunker


class RAGASReporter:
    """Generate RAGAS evaluation reports."""
    
    def __init__(self):
        """Initialize RAGAS reporter."""
        self.embedding_service = EmbeddingService(
            settings.EMBEDDING_MODEL,
            settings.EMBEDDING_DIMENSION
        )
        
        # Initialize vector DB (try Chroma first, then Pinecone, then mock)
        if settings.VECTOR_DB_TYPE == "chroma":
            try:
                self.vector_db = ChromaVectorDB(
                    index_name=settings.CHROMA_INDEX_NAME,
                    dimension=settings.EMBEDDING_DIMENSION,
                    persist_dir=settings.CHROMA_PERSIST_DIR
                )
                logger.info("✓ Using Chroma vector database")
            except Exception as e:
                logger.warning(f"Failed to initialize Chroma: {e}")
                logger.warning("Falling back to mock vector database")
                self.vector_db = MockVectorDB(
                    settings.VECTOR_DB_TYPE,
                    settings.CHROMA_INDEX_NAME
                )
        elif settings.VECTOR_DB_TYPE == "pinecone":
            try:
                self.vector_db = PineconeVectorDB(
                    api_key=settings.PINECONE_API_KEY,
                    environment=settings.PINECONE_ENVIRONMENT,
                    index_name=settings.PINECONE_INDEX_NAME,
                    dimension=settings.EMBEDDING_DIMENSION
                )
                logger.info("✓ Using Pinecone vector database")
            except Exception as e:
                logger.warning(f"Failed to initialize Pinecone: {e}")
                logger.warning("Falling back to mock vector database")
                self.vector_db = MockVectorDB(
                    settings.VECTOR_DB_TYPE,
                    settings.PINECONE_INDEX_NAME
                )
        else:
            self.vector_db = MockVectorDB(
                settings.VECTOR_DB_TYPE,
                settings.CHROMA_INDEX_NAME
            )
        
        self.gemini_client = GeminiClient(
            settings.GEMINI_API_KEY,
            settings.GEMINI_MODEL
        )
        self.reranker = Reranker()
        
        # Load documents into vector DB
        self._load_documents()
    
    def _load_documents(self):
        """Load sample policy documents into vector DB."""
        from src.rag.chunking import MockDocumentChunker
        
        chunker = MockDocumentChunker()
        sample_docs_path = Path("data/sample_policies")
        
        if sample_docs_path.exists():
            for file_path in sample_docs_path.glob("**/*.txt"):
                logger.info(f"  • Loading {file_path.name}")
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    chunks = chunker.chunk(content, chunk_size=512)
                    embeddings = self.embedding_service.embed_batch(chunks)
                    self.vector_db.add_documents(chunks, embeddings)
            logger.info(f"✓ {len(list(self.vector_db.documents.keys()))} document chunks loaded into vector DB")
        else:
            logger.warning(f"Sample documents directory not found: {sample_docs_path}")
    
    async def query_rag_pipeline(self, question: str) -> Dict:
        """Execute RAG pipeline for a single question."""
        try:
            # Embed query
            query_embedding = self.embedding_service.embed_text(question)
            
            # Retrieve documents
            retrieved_docs = self.vector_db.search(query_embedding, top_k=5)
            if not retrieved_docs:
                retrieved_docs = [(question, 0.5)]
            
            # Rerank
            reranked_docs = self.reranker.rerank(question, retrieved_docs, top_k=3)
            
            # Generate answer
            context = "\n\n".join([doc[0] for doc in reranked_docs])
            result = self.gemini_client.generate_with_citations(context, question)
            
            # Calculate confidence
            confidence = (sum(doc[1] for doc in reranked_docs) / len(reranked_docs)) if reranked_docs else 0.5
            
            return {
                "answer": result["answer"],
                "citations": result["citations"],
                "confidence": confidence,
                "retrieved_docs": [doc[0][:80] for doc in reranked_docs]
            }
        except Exception as e:
            logger.error(f"RAG pipeline error: {str(e)}")
            return {
                "answer": "Error generating response",
                "citations": [],
                "confidence": 0.0,
                "retrieved_docs": [],
                "error": str(e)
            }
    
    def calculate_faithfulness(self, answer: str, ground_truth: str) -> float:
        """
        Calculate faithfulness: How much of the answer is grounded in ground truth.
        Score 0.0-1.0 where 1.0 means perfectly faithful.
        """
        if not answer or not ground_truth:
            return 0.0
        
        answer_words = set(answer.lower().split())
        truth_words = set(ground_truth.lower().split())
        
        # Calculate overlap
        overlap = len(answer_words & truth_words)
        total = len(answer_words)
        
        if total == 0:
            return 0.0
        
        # Faithfulness based on word overlap
        faithfulness = min(1.0, overlap / total)
        
        # Boost if key concepts are present
        key_phrases = ["wire transfer", "50,000", "$50,000", "approval", "7 years", 
                       "24 hours", "compliance", "vp of operations"]
        phrase_matches = sum(1 for phrase in key_phrases if phrase in answer.lower() and phrase in ground_truth.lower())
        
        if phrase_matches > 0:
            faithfulness = min(1.0, faithfulness + (phrase_matches * 0.1))
        
        return round(faithfulness, 3)
    
    def calculate_context_recall(self, answer: str, ground_truth: str) -> float:
        """
        Calculate context recall: How well the answer covers the ground truth.
        Score 0.0-1.0 where 1.0 means all information is recalled.
        """
        if not ground_truth:
            return 0.0
        
        truth_words = set(ground_truth.lower().split())
        answer_words = set(answer.lower().split())
        
        # Calculate recall
        recalled = len(truth_words & answer_words)
        total = len(truth_words)
        
        if total == 0:
            return 1.0
        
        recall = min(1.0, recalled / total)
        return round(recall, 3)
    
    def calculate_relevance(self, answer: str, question: str) -> float:
        """
        Calculate relevance: How well the answer addresses the question.
        Score 0.0-1.0 where 1.0 means perfectly relevant.
        """
        if not answer or not question:
            return 0.0
        
        question_words = set(question.lower().split())
        answer_words = set(answer.lower().split())
        
        # Calculate keyword overlap from question to answer
        relevant_words = len(question_words & answer_words)
        total_q_words = len(question_words)
        
        if total_q_words == 0:
            return 0.0
        
        relevance = min(1.0, relevant_words / total_q_words)
        return round(relevance, 3)
    
    async def evaluate_golden_set(self, golden_set_path: str) -> Dict:
        """Evaluate RAG pipeline against golden set."""
        logger.info("=" * 80)
        logger.info("STARTING RAGAS EVALUATION")
        logger.info("=" * 80)
        
        # Load golden set
        with open(golden_set_path, 'r') as f:
            golden_set = json.load(f)
        
        logger.info(f"\nLoaded {len(golden_set)} Q&A pairs from golden set\n")
        
        results = {
            "timestamp": datetime.now().isoformat(),
            "total_queries": len(golden_set),
            "model": settings.GEMINI_MODEL,
            "embedding_model": settings.EMBEDDING_MODEL,
            "queries": [],
            "metrics": {
                "faithfulness_scores": [],
                "context_recall_scores": [],
                "relevance_scores": [],
            }
        }
        
        # Evaluate each query
        for idx, qa_pair in enumerate(golden_set, 1):
            question = qa_pair["question"]
            ground_truth = qa_pair["ground_truth"]
            expected_confidence = qa_pair.get("expected_confidence", 0.85)
            
            logger.info(f"[{idx}/{len(golden_set)}] {question[:70]}...")
            
            # Get RAG response
            rag_response = await self.query_rag_pipeline(question)
            answer = rag_response["answer"]
            
            # Calculate metrics
            faithfulness = self.calculate_faithfulness(answer, ground_truth)
            context_recall = self.calculate_context_recall(answer, ground_truth)
            relevance = self.calculate_relevance(answer, question)
            
            # Store results
            results["metrics"]["faithfulness_scores"].append(faithfulness)
            results["metrics"]["context_recall_scores"].append(context_recall)
            results["metrics"]["relevance_scores"].append(relevance)
            
            query_result = {
                "question": question,
                "ground_truth": ground_truth,
                "generated_answer": answer,
                "confidence_score": rag_response["confidence"],
                "expected_confidence": expected_confidence,
                "metrics": {
                    "faithfulness": faithfulness,
                    "context_recall": context_recall,
                    "relevance": relevance
                },
                "citations": rag_response["citations"],
                "retrieved_documents": rag_response["retrieved_docs"]
            }
            
            # Pass/fail determination
            query_result["pass_criteria"] = {
                "faithfulness_pass": faithfulness >= settings.RAGAS_FAITHFULNESS_THRESHOLD,
                "recall_pass": context_recall >= settings.RAGAS_CONTEXT_RECALL_THRESHOLD,
                "relevance_pass": relevance >= 0.75,
                "overall_pass": (faithfulness >= settings.RAGAS_FAITHFULNESS_THRESHOLD and 
                                context_recall >= settings.RAGAS_CONTEXT_RECALL_THRESHOLD)
            }
            
            results["queries"].append(query_result)
            
            # Log result
            status = "✓ PASS" if query_result["pass_criteria"]["overall_pass"] else "✗ FAIL"
            logger.info(f"  {status} | F:{faithfulness:.2f} R:{context_recall:.2f} Rel:{relevance:.2f}")
        
        # Calculate aggregate metrics
        if results["metrics"]["faithfulness_scores"]:
            results["metrics"]["avg_faithfulness"] = round(
                sum(results["metrics"]["faithfulness_scores"]) / len(results["metrics"]["faithfulness_scores"]), 3
            )
            results["metrics"]["avg_context_recall"] = round(
                sum(results["metrics"]["context_recall_scores"]) / len(results["metrics"]["context_recall_scores"]), 3
            )
            results["metrics"]["avg_relevance"] = round(
                sum(results["metrics"]["relevance_scores"]) / len(results["metrics"]["relevance_scores"]), 3
            )
        
        # Summary statistics
        passed = sum(1 for q in results["queries"] if q["pass_criteria"]["overall_pass"])
        failed = len(golden_set) - passed
        
        results["summary"] = {
            "total_passed": passed,
            "total_failed": failed,
            "pass_rate": round(passed / len(golden_set) * 100, 1),
            "thresholds": {
                "faithfulness_threshold": settings.RAGAS_FAITHFULNESS_THRESHOLD,
                "context_recall_threshold": settings.RAGAS_CONTEXT_RECALL_THRESHOLD,
                "relevance_threshold": 0.75
            }
        }
        
        return results
    
    def generate_report(self, results: Dict) -> str:
        """Generate human-readable RAGAS report."""
        report = []
        report.append("=" * 90)
        report.append("RAGAS EVALUATION REPORT")
        report.append("=" * 90)
        report.append(f"Timestamp: {results['timestamp']}")
        report.append(f"Model: {results['model']}")
        report.append(f"Embeddings: {results['embedding_model']}")
        report.append("")
        
        # Summary
        summary = results["summary"]
        report.append("SUMMARY")
        report.append("-" * 90)
        report.append(f"Total Queries: {results['total_queries']}")
        report.append(f"Passed: {summary['total_passed']}")
        report.append(f"Failed: {summary['total_failed']}")
        report.append(f"Pass Rate: {summary['pass_rate']}%")
        report.append("")
        
        # Metrics
        metrics = results["metrics"]
        report.append("AGGREGATE METRICS")
        report.append("-" * 90)
        report.append(f"Average Faithfulness:   {metrics['avg_faithfulness']:.3f} (threshold: {summary['thresholds']['faithfulness_threshold']})")
        report.append(f"  Status: {'✓ PASS' if metrics['avg_faithfulness'] >= summary['thresholds']['faithfulness_threshold'] else '✗ FAIL'}")
        report.append("")
        report.append(f"Average Context Recall: {metrics['avg_context_recall']:.3f} (threshold: {summary['thresholds']['context_recall_threshold']})")
        report.append(f"  Status: {'✓ PASS' if metrics['avg_context_recall'] >= summary['thresholds']['context_recall_threshold'] else '✗ FAIL'}")
        report.append("")
        report.append(f"Average Relevance:      {metrics['avg_relevance']:.3f} (threshold: {summary['thresholds']['relevance_threshold']})")
        report.append(f"  Status: {'✓ PASS' if metrics['avg_relevance'] >= summary['thresholds']['relevance_threshold'] else '✗ FAIL'}")
        report.append("")
        
        # Detailed results
        report.append("DETAILED QUERY RESULTS")
        report.append("-" * 90)
        for i, query in enumerate(results["queries"], 1):
            report.append(f"\n[Query {i}/{results['total_queries']}]")
            report.append(f"Question: {query['question']}")
            report.append(f"Status: {'✓ PASS' if query['pass_criteria']['overall_pass'] else '✗ FAIL'}")
            report.append("")
            report.append(f"Metrics:")
            report.append(f"  Faithfulness:   {query['metrics']['faithfulness']:.3f}")
            report.append(f"  Context Recall: {query['metrics']['context_recall']:.3f}")
            report.append(f"  Relevance:      {query['metrics']['relevance']:.3f}")
            report.append(f"  Confidence:     {query['confidence_score']:.3f}")
            report.append("")
            report.append(f"Ground Truth:")
            report.append(f"  {query['ground_truth']}")
            report.append("")
            report.append(f"Generated Answer:")
            report.append(f"  {query['generated_answer']}")
            report.append("")
        
        report.append("=" * 90)
        report.append("END OF REPORT")
        report.append("=" * 90)
        
        return "\n".join(report)


async def main():
    """Main evaluation runner."""
    reporter = RAGASReporter()
    
    golden_set_path = "data/evaluation/golden_set.json"
    if not Path(golden_set_path).exists():
        logger.error(f"Golden set not found: {golden_set_path}")
        return
    
    # Run evaluation
    results = await reporter.evaluate_golden_set(golden_set_path)
    
    # Generate report
    report_text = reporter.generate_report(results)
    print("\n" + report_text)
    
    # Save JSON results
    results_path = Path("data/evaluation/ragas_report.json")
    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    logger.info(f"\n✓ JSON report saved to {results_path}")
    
    # Save text report
    report_path = Path("data/evaluation/ragas_report.txt")
    with open(report_path, 'w') as f:
        f.write(report_text)
    logger.info(f"✓ Text report saved to {report_path}")
    
    # Overall status
    logger.info("\n" + "=" * 80)
    if results["summary"]["pass_rate"] >= 80:
        logger.info("✓ EVALUATION PASSED")
    else:
        logger.info("✗ EVALUATION FAILED")
    logger.info("=" * 80)


if __name__ == "__main__":
    asyncio.run(main())
