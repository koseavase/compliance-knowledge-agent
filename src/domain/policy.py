"""Policy Domain - DDD Bounded Context."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List, Optional

class PolicyType(str, Enum):
    """Policy document types."""
    OPERATIONAL = "operational"
    COMPLIANCE = "compliance"
    RISK = "risk"
    AML = "aml"
    KYC = "kyc"

@dataclass
class PolicyDocument:
    """Policy document aggregate root."""
    id: str
    title: str
    content: str
    policy_type: PolicyType
    created_at: datetime
    updated_at: datetime
    version: int
    jurisdiction: str
    approved_by: Optional[str] = None
    effective_date: Optional[datetime] = None
    retirement_date: Optional[datetime] = None
    tags: List[str] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []

@dataclass
class PolicySection:
    """Policy document section."""
    section_id: str
    title: str
    content: str
    policy_id: str
    order: int

@dataclass
class PolicyApproval:
    """Policy approval event."""
    policy_id: str
    approved_by: str
    approved_at: datetime
    approval_notes: str
    approval_level: str  # draft, review, approved, retired

class PolicyRepository:
    """Policy repository interface."""
    
    def save(self, policy: PolicyDocument) -> str:
        """Save policy and return ID."""
        pass
    
    def get_by_id(self, policy_id: str) -> PolicyDocument:
        """Get policy by ID."""
        pass
    
    def find_by_jurisdiction(self, jurisdiction: str) -> List[PolicyDocument]:
        """Find policies by jurisdiction."""
        pass
    
    def find_by_type(self, policy_type: PolicyType) -> List[PolicyDocument]:
        """Find policies by type."""
        pass
