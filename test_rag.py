"""Test the RAG pipeline and API endpoints."""
import asyncio
import httpx
import json
from pathlib import Path

async def test_query_api():
    """Test the query API endpoint."""
    async with httpx.AsyncClient() as client:
        # Test wire transfer question
        response = await client.post(
            "http://localhost:8000/api/v1/query",
            json={
                "question": "What is the maximum transaction amount for wire transfers without additional approval?",
                "jurisdiction": "US",
                "context_type": "policy"
            }
        )
        
        print("=" * 70)
        print("TEST: Wire Transfer Query")
        print("=" * 70)
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✓ Query successful")
            print(f"Query ID: {result['query_id']}")
            print(f"Question: {result['question']}")
            print(f"\nAnswer: {result['answer']}")
            print(f"\nConfidence Score: {result['confidence_score']:.2%}")
            print(f"Approval Status: {result['approval_status']}")
            
            if result['citations']:
                print(f"\nCitations ({len(result['citations'])}):")
                for i, citation in enumerate(result['citations'][:2], 1):
                    print(f"  {i}. {citation.get('text', 'N/A')}")
            
            if result['source_documents']:
                print(f"\nSource Documents ({len(result['source_documents'])}):")
                for i, doc in enumerate(result['source_documents'][:2], 1):
                    print(f"  {i}. {doc}")
            
            return True
        else:
            print(f"✗ Query failed: {response.status_code}")
            print(response.text)
            return False

async def test_health_check():
    """Test the health check endpoint."""
    async with httpx.AsyncClient() as client:
        response = await client.get("http://localhost:8000/health")
        
        print("\n" + "=" * 70)
        print("TEST: Health Check")
        print("=" * 70)
        
        if response.status_code == 200:
            result = response.json()
            print(f"✓ Health check passed")
            print(f"Status: {result['status']}")
            print(f"Service: {result['service']}")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False

async def main():
    """Run all tests."""
    print("\nCOMPLIANCE KNOWLEDGE AGENT - RAG PIPELINE TEST\n")
    
    # Test health check
    health_ok = await test_health_check()
    
    # Test query API
    query_ok = await test_query_api()
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Health Check: {'✓ PASS' if health_ok else '✗ FAIL'}")
    print(f"Query API: {'✓ PASS' if query_ok else '✗ FAIL'}")
    print(f"\nOverall: {'✓ ALL TESTS PASSED' if health_ok and query_ok else '✗ SOME TESTS FAILED'}")
    print("=" * 70)
    
    # Save test results
    results = {
        "timestamp": Path("test_rag.py").stat().st_mtime,
        "health_check": health_ok,
        "query_api": query_ok,
        "status": "success" if health_ok and query_ok else "failure"
    }
    
    with open("data/evaluation/test_results.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print("\n✓ Test results saved to data/evaluation/test_results.json")

if __name__ == "__main__":
    asyncio.run(main())
