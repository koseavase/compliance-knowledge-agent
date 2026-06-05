"""Tests for domain models."""
import pytest
from datetime import datetime, timedelta
from src.domain.policy import PolicyDocument, PolicyType

def test_policy_document_creation():
    """Test policy document creation."""
    policy = PolicyDocument(
        id="POL-001",
        title="Data Retention Policy",
        content="Customer records must be retained for 7 years...",
        policy_type=PolicyType.COMPLIANCE,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        version=1,
        jurisdiction="US",
        tags=["data", "retention", "privacy"]
    )
    
    assert policy.id == "POL-001"
    assert policy.policy_type == PolicyType.COMPLIANCE
    assert "data" in policy.tags

def test_policy_approval_workflow():
    """Test policy approval workflow."""
    # TODO: Test policy approval state transitions
    pass
