"""Security utilities."""
import hashlib
import uuid
from datetime import datetime

def generate_query_id() -> str:
    """Generate unique query ID."""
    return str(uuid.uuid4())

def hash_query(question: str) -> str:
    """Hash query for deduplication."""
    return hashlib.sha256(question.encode()).hexdigest()

def get_timestamp() -> str:
    """Get current timestamp in ISO format."""
    return datetime.utcnow().isoformat()
