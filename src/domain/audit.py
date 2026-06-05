"""Audit Domain - DDD Bounded Context."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List, Optional, Dict, Any

class FindingSeverity(str, Enum):
    """Audit finding severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

class FindingStatus(str, Enum):
    """Audit finding status."""
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    DEFERRED = "deferred"

@dataclass
class AuditFinding:
    """Audit finding aggregate root."""
    id: str
    title: str
    description: str
    severity: FindingSeverity
    status: FindingStatus
    finding_date: datetime
    area: str  # compliance, operational, security, etc.
    related_policies: List[str]
    related_regulations: List[str]
    remediation_plan: Optional[str] = None
    remediation_deadline: Optional[datetime] = None
    responsible_party: Optional[str] = None

@dataclass
class RiskAssessment:
    """Risk assessment linked to audit findings."""
    assessment_id: str
    finding_id: str
    risk_level: str  # high, medium, low
    impact_areas: List[str]
    likelihood: str
    remediation_priority: int

@dataclass
class QueryAuditLog:
    """Audit log for compliance query."""
    query_id: str
    timestamp: datetime
    user_id: str
    question: str
    answer_summary: str
    confidence_score: float
    approval_status: str  # pending, approved, rejected
    approval_notes: Optional[str] = None
    approved_by: Optional[str] = None
    approved_at: Optional[datetime] = None
    source_documents: List[str] = None
    
    def __post_init__(self):
        if self.source_documents is None:
            self.source_documents = []

@dataclass
class ComplianceMetrics:
    """Metrics for compliance monitoring."""
    period_start: datetime
    period_end: datetime
    total_queries: int
    approved_queries: int
    rejected_queries: int
    escalated_queries: int
    avg_confidence_score: float
    avg_approval_time_hours: float
    compliance_score: float  # 0-100

class AuditRepository:
    """Audit repository interface."""
    
    def save_finding(self, finding: AuditFinding) -> str:
        """Save audit finding."""
        pass
    
    def get_finding(self, finding_id: str) -> AuditFinding:
        """Get audit finding by ID."""
        pass
    
    def find_by_severity(self, severity: FindingSeverity) -> List[AuditFinding]:
        """Find findings by severity."""
        pass
    
    def find_by_status(self, status: FindingStatus) -> List[AuditFinding]:
        """Find findings by status."""
        pass
    
    def save_query_log(self, log: QueryAuditLog) -> str:
        """Save query audit log."""
        pass
    
    def get_compliance_metrics(self, start_date: datetime, end_date: datetime) -> ComplianceMetrics:
        """Get compliance metrics for period."""
        pass
