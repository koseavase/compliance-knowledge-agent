"""Regulation Domain - DDD Bounded Context."""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import List, Optional

class RegulatoryBody(str, Enum):
    """Regulatory bodies."""
    OCC = "occ"  # Office of Comptroller of Currency
    FDIC = "fdic"  # Federal Deposit Insurance Corp
    FED = "fed"  # Federal Reserve
    SEC = "sec"  # Securities & Exchange Commission
    FinCEN = "fincen"  # Financial Crimes Enforcement Network
    CFPB = "cfpb"  # Consumer Financial Protection Bureau

@dataclass
class RegulatoryBulletin:
    """Regulatory bulletin aggregate root."""
    id: str
    title: str
    content: str
    issuing_body: RegulatoryBody
    issued_date: datetime
    effective_date: datetime
    jurisdiction: str
    severity: str  # critical, high, medium, low
    tags: List[str] = None
    related_policies: List[str] = None
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.related_policies is None:
            self.related_policies = []

@dataclass
class ComplianceRequirement:
    """Specific compliance requirement from regulation."""
    requirement_id: str
    bulletin_id: str
    text: str
    deadline: Optional[datetime] = None
    related_policies: List[str] = None
    
    def __post_init__(self):
        if self.related_policies is None:
            self.related_policies = []

@dataclass
class JurisdictionMapping:
    """Map regulatory requirements to jurisdictions."""
    regulation_id: str
    jurisdiction: str
    applicability: str  # mandatory, recommended, informational
    applies_to_business_units: List[str]

class RegulationRepository:
    """Regulation repository interface."""
    
    def save(self, bulletin: RegulatoryBulletin) -> str:
        """Save regulatory bulletin."""
        pass
    
    def get_by_id(self, bulletin_id: str) -> RegulatoryBulletin:
        """Get bulletin by ID."""
        pass
    
    def find_by_jurisdiction(self, jurisdiction: str) -> List[RegulatoryBulletin]:
        """Find regulations by jurisdiction."""
        pass
    
    def find_by_body(self, regulatory_body: RegulatoryBody) -> List[RegulatoryBulletin]:
        """Find regulations by issuing body."""
        pass
