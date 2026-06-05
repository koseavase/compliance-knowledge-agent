"""Sample compliance policies for testing."""

# DATA RETENTION POLICY
DATA_RETENTION_POLICY = """
COMPLIANCE POLICY: DATA RETENTION

Section 1: Overview
This policy establishes requirements for retention of customer financial records, transaction data, 
and supporting documentation. All retention periods comply with regulatory requirements of the OCC, 
FDIC, and FinCEN.

Section 2: Customer Records Retention
2.1 Customer Identification Information
- Account applications: 7 years after account closure
- Know Your Customer (KYC) documentation: 7 years after account closure
- Beneficial ownership documents: 7 years minimum

2.2 Transaction Records
- Deposit transactions: 7 years
- Withdrawal transactions: 7 years
- Wire transfers: 7 years
- ACH transactions: 7 years
- Check images: 7 years (minimum 5 years after last transaction)

2.3 Audit Trail Records
- Login records: 3 years
- Account access logs: 3 years
- System changes: 3 years (indefinite for critical changes)

Section 3: Regulatory Reporting Records
- Suspicious Activity Reports (SARs): 5 years
- Currency Transaction Reports (CTRs): 5 years
- Compliance examination files: 5 years

Section 4: Exceptions
- Legal holds: Retain until legal matter resolved + 2 years
- Litigation support: Retain until conclusion + 2 years
- Regulatory inquiries: Retain as directed by regulator

Section 5: Destruction
All records must be securely destroyed after retention period expires.
Destruction must be documented with date, method, and approver.
"""

# WIRE TRANSFER APPROVAL POLICY
WIRE_TRANSFER_POLICY = """
OPERATIONAL POLICY: WIRE TRANSFER APPROVALS

Section 1: Purpose
This policy establishes approval requirements for domestic and international wire transfers 
to prevent fraud and ensure compliance with AML regulations.

Section 2: Approval Thresholds

2.1 Domestic Wire Transfers
- Under $50,000: Standard approval (one officer)
- $50,000 - $250,000: Supervisory approval (senior officer)
- Over $250,000: VP-level approval + compliance review

2.2 International Wire Transfers  
- Under $25,000: Supervisory approval
- $25,000 - $100,000: VP-level approval + AML check
- Over $100,000: EVP approval + enhanced due diligence

Section 3: Beneficiary Verification
All wire transfers require:
- Beneficiary name match check
- Beneficiary bank verification (if international)
- OFAC sanctions list check
- Transaction purpose documentation

Section 4: Limits per Customer
- Daily limit: $500,000 aggregate
- Monthly limit: $5,000,000 aggregate
- Exception: Written approval required

Section 5: Processing Timeline
- Same-day delivery required if approved before 2 PM
- Next-day delivery if approved after 2 PM
"""

# COMPLIANCE TRAINING POLICY
COMPLIANCE_TRAINING_POLICY = """
COMPLIANCE POLICY: MANDATORY TRAINING

Section 1: Annual Training Requirements
All employees must complete annual compliance training covering:
- AML/KYC requirements
- Fraud prevention
- Information security
- Ethics and conflicts of interest
- Regulatory expectations

Deadline: February 28 annually
Required passing score: 80%

Section 2: Role-Based Training
2.1 High-Risk Roles (Tellers, Loan Officers, Compliance Staff)
- Annual compliance training: Required
- Quarterly AML refresher: Required
- Specialized training: As needed (>1 time/year)

2.2 Standard Roles (Operations, HR, Management)
- Annual compliance training: Required
- Quarterly refresher: Recommended

2.3 Executive Staff
- Annual compliance training: Required
- Governance training: Annual
- Board-level compliance briefing: Quarterly

Section 3: New Hire Training
All new employees must complete:
- General compliance orientation: Day 1
- Role-specific training: Week 1
- Full annual training: If hired after September (required before year-end)

Section 4: Documentation
Training completion documented in Learning Management System (LMS)
Records retained for 7 years for audit purposes
"""

SAMPLE_POLICIES = {
    "data_retention": DATA_RETENTION_POLICY,
    "wire_transfers": WIRE_TRANSFER_POLICY,
    "compliance_training": COMPLIANCE_TRAINING_POLICY
}
