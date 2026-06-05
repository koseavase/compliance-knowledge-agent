"""Integration tests for API endpoints."""
import pytest
from fastapi.testclient import TestClient
from src.main import app

@pytest.fixture
def client():
    """Create test client."""
    return TestClient(app)

def test_health_endpoint(client):
    """Test health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_query_endpoint_basic(client):
    """Test basic query endpoint."""
    payload = {
        "question": "What is the data retention policy?",
        "jurisdiction": "US",
        "context_type": "policy"
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "query_id" in data
    assert "answer" in data
    assert "confidence_score" in data

def test_query_endpoint_missing_question(client):
    """Test query with missing question."""
    payload = {
        "jurisdiction": "US"
    }
    response = client.post("/api/v1/query", json=payload)
    assert response.status_code == 422  # Validation error
