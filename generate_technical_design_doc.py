from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_code_block(doc, text, language="text"):
    """Add a code/diagram block with monospace font"""
    p = doc.add_paragraph(text)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.right_indent = Inches(0.25)
    for run in p.runs:
        run.font.name = 'Courier New'
        run.font.size = Pt(9)
    p.style = 'Normal'
    return p

def add_heading(doc, text, level):
    return doc.add_heading(text, level=level)

def create_technical_design_document():
    """Create comprehensive technical design document with diagrams"""
    doc = Document()
    
    # Title
    title = doc.add_heading('Compliance Knowledge Agent', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('Technical Design Document')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_format = subtitle.runs[0].font
    subtitle_format.size = Pt(14)
    subtitle_format.italic = True
    
    subtitle2 = doc.add_paragraph('Component Architecture & Sequence Diagrams')
    subtitle2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle2_format = subtitle2.runs[0].font
    subtitle2_format.size = Pt(11)
    
    # Table of Contents
    add_heading(doc, 'Table of Contents', 1)
    toc_items = [
        '1. System Architecture Overview',
        '2. Component Architecture',
        '3. Component Responsibilities',
        '4. Query Processing Sequence',
        '5. Approval Workflow Sequence',
        '6. Data Flow Diagrams',
        '7. Technology Stack Details',
        '8. API Specifications',
        '9. Database Schema',
        '10. Error Handling & Resilience',
    ]
    for item in toc_items:
        doc.add_paragraph(item, style='List Bullet')
    
    # System Architecture Overview
    add_heading(doc, '1. System Architecture Overview', 1)
    
    doc.add_paragraph('The Compliance Knowledge Agent follows a three-tier architecture:')
    
    add_code_block(doc, '''
┌────────────────────────────────────────────────────────────────┐
│                    PRESENTATION TIER                          │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │        React Frontend (Port 3000)                        │ │
│  │  ┌─────────┬──────────┬───────────┬──────────┬────────┐  │ │
│  │  │ Header  │  Query   │ Results  │Approval │Audit   │  │ │
│  │  │         │Interface │ Display  │ Gate    │Log     │  │ │
│  │  └─────────┴──────────┴───────────┴──────────┴────────┘  │ │
│  └──────────────────┬───────────────────────────────────────┘ │
└─────────────────────┼──────────────────────────────────────────┘
                      │ HTTP/JSON (Vite Proxy)
                      ▼
┌────────────────────────────────────────────────────────────────┐
│                     API TIER                                   │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │     FastAPI Backend (Port 8000)                          │ │
│  │  ┌──────────┬──────────┬──────────┬──────────────────┐  │ │
│  │  │  Query   │Approval  │ Audit    │ Health/Config   │  │ │
│  │  │  Router  │  Router  │  Router  │ Endpoints       │  │ │
│  │  └────┬─────┴────┬─────┴────┬─────┴────────┬────────┘  │ │
│  └───────┼──────────┼──────────┼──────────────┼───────────┘ │
└──────────┼──────────┼──────────┼──────────────┼──────────────┘
           │          │          │              │
           ▼          ▼          ▼              ▼
┌────────────────────────────────────────────────────────────────┐
│                   DATA & AI TIER                               │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │              RAG Pipeline                               │ │
│  │  ┌─────────────┐  ┌──────────┐  ┌──────────────────┐  │ │
│  │  │ Embeddings  │  │ Chunking │  │ Retrieval        │  │ │
│  │  │ Service     │  │ Service  │  │ & Reranking      │  │ │
│  │  └─────────────┘  └──────────┘  └──────────────────┘  │ │
│  └──────────────────────────────────────────────────────────┘ │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────────────┐ │ │
│  │  │   Gemini   │  │  Chroma    │  │  Audit Log Store   │ │ │
│  │  │   Client   │  │  Vector DB │  │  (JSON/Database)   │ │ │
│  │  └────────────┘  └────────────┘  └────────────────────┘ │ │
│  └──────────────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────┘
''')
    
    # Component Architecture
    add_heading(doc, '2. Component Architecture', 1)
    
    doc.add_paragraph('Detailed component breakdown with dependencies:')
    
    add_code_block(doc, '''
┌─────────────────────────────────────────────────────────────────┐
│                    FRONTEND (React)                             │
├─────────────────────────────────────────────────────────────────┤
│ ┌─────────────────────────────────────────────────────────────┐ │
│ │ App.jsx (Main Container)                                    │ │
│ │ ├─ Header.jsx                                              │ │
│ │ ├─ QueryInterface.jsx                                      │ │
│ │ │  ├─ Query form with jurisdiction filter                 │ │
│ │ │  └─ Example questions carousel                           │ │
│ │ ├─ ResultsDisplay.jsx                                      │ │
│ │ │  ├─ Confidence score indicator                           │ │
│ │ │  ├─ Answer text with citations                           │ │
│ │ │  └─ Source document list                                 │ │
│ │ ├─ ApprovalGate.jsx                                        │ │
│ │ │  ├─ Pending approval list                                │ │
│ │ │  ├─ Approval checklist                                   │ │
│ │ │  └─ Approve/Reject buttons                               │ │
│ │ └─ AuditLog.jsx                                            │ │
│ │    ├─ Query history table                                  │ │
│ │    ├─ Approval timeline                                    │ │
│ │    └─ Statistics dashboard                                 │ │
│ └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND (FastAPI)                            │
├─────────────────────────────────────────────────────────────────┤
│ ┌────────────────────────────────────────────────────────────┐  │
│ │ main.py (FastAPI Application)                             │  │
│ └────────────────────────────────────────────────────────────┘  │
│          │                  │                    │               │
│          ▼                  ▼                    ▼               │
│ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐   │
│ │ api/query.py    │ │ api/approval.py │ │ api/audit.py    │   │
│ │                 │ │                 │ │                 │   │
│ │ POST /query     │ │ POST /approve   │ │ GET /audit/logs │   │
│ │ GET /health     │ │ GET /pending    │ │ GET /stats      │   │
│ └────────┬────────┘ └────────┬────────┘ └────────┬────────┘   │
│          │                   │                   │              │
│          └───────────────────┼───────────────────┘              │
│                              ▼                                   │
│                 ┌──────────────────────────┐                    │
│                 │  RAG Pipeline Service    │                    │
│                 │  (LangChain Orchestration)                    │
│                 └────────┬─────────────────┘                    │
│                          │                                       │
│      ┌───────────────────┼───────────────────┐                 │
│      ▼                   ▼                   ▼                  │
│ ┌─────────────┐   ┌──────────────┐   ┌──────────────┐          │
│ │ Retrieval   │   │  Embeddings  │   │   Gemini     │          │
│ │ Service     │   │  Service     │   │   Client     │          │
│ │             │   │              │   │              │          │
│ │ • Search    │   │ • Encode text│   │ • Generate   │          │
│ │ • Rerank    │   │ • Similarity │   │ • Score      │          │
│ │ • Context   │   │   matching   │   │ • Citations  │          │
│ └─────────────┘   └──────────────┘   └──────────────┘          │
│      │                   │                   │                  │
│      └───────────────────┼───────────────────┘                 │
│                          ▼                                       │
│                ┌──────────────────────┐                         │
│                │  Vector Database     │                         │
│                │  (Chroma/Pinecone)   │                         │
│                └──────────────────────┘                         │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                  DOMAIN LAYER (DDD)                             │
├─────────────────────────────────────────────────────────────────┤
│ ┌────────────────┐  ┌────────────────┐  ┌────────────────┐    │
│ │ Policy Context │  │Regulation      │  │ Audit Context  │    │
│ │                │  │Context         │  │                │    │
│ │ • PolicyDoc    │  │ • RegBulletin  │  │ • AuditEntry   │    │
│ │ • Version      │  │ • Jurisdiction │  │ • Approval     │    │
│ │ • Metadata     │  │ • Mapping      │  │ • Decision     │    │
│ └────────────────┘  └────────────────┘  └────────────────┘    │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│              INFRASTRUCTURE LAYER                               │
├─────────────────────────────────────────────────────────────────┤
│ ┌──────────────┐  ┌──────────────┐  ┌──────────────┐           │
│ │ Vector DB    │  │ Config       │  │ Logger       │           │
│ │ Service      │  │ Service      │  │ Service      │           │
│ └──────────────┘  └──────────────┘  └──────────────┘           │
└─────────────────────────────────────────────────────────────────┘
''')
    
    # Component Responsibilities
    add_heading(doc, '3. Component Responsibilities', 1)
    
    components = [
        ('Header.jsx', 'Navigation, branding, tab switching'),
        ('QueryInterface.jsx', 'Query input, jurisdiction selection, example questions'),
        ('ResultsDisplay.jsx', 'Answer rendering, confidence scoring, citation display'),
        ('ApprovalGate.jsx', 'Pending queries, approval checklist, decision workflow'),
        ('AuditLog.jsx', 'Query history, approval timeline, statistics'),
        ('Query Router (api/query.py)', 'Handle POST /query, invoke RAG pipeline'),
        ('Approval Router (api/approval.py)', 'Manage approval workflow, confidence thresholds'),
        ('Audit Router (api/audit.py)', 'Log queries/approvals, retrieve history'),
        ('Retrieval Service', 'Vector search, document ranking, context assembly'),
        ('Embeddings Service', 'Text encoding, similarity calculation'),
        ('Gemini Client', 'LLM calls, response generation, confidence scoring'),
        ('Vector DB', 'Store/retrieve embeddings, manage document chunks'),
        ('Policy Domain', 'Policy models, versioning, compliance rules'),
        ('Audit Domain', 'Audit trail, approval decisions, compliance tracking'),
    ]
    
    for comp, resp in components:
        p = doc.add_paragraph(f'{comp}: ', style='List Bullet')
        p.add_run(resp).italic = True
    
    # Query Processing Sequence
    add_heading(doc, '4. Query Processing Sequence Diagram', 1)
    
    doc.add_paragraph('End-to-end flow from user query to response delivery:')
    
    add_code_block(doc, '''
User          Frontend      Backend      RAG          Vector DB    Gemini
  │              │            │           │              │            │
  │  1. Submit   │            │           │              │            │
  │  Query       │            │           │              │            │
  ├─────────────>│            │           │              │            │
  │              │ 2. POST    │           │              │            │
  │              │ /query     │           │              │            │
  │              ├───────────>│           │              │            │
  │              │            │ 3. Parse │              │            │
  │              │            │ Query    │              │            │
  │              │            ├──────────────────┐      │            │
  │              │            │                  │      │            │
  │              │            │ 4. Encode Query  │      │            │
  │              │            │ to Embedding     │      │            │
  │              │            │                  │      │            │
  │              │            │ 5. Vector Search │      │            │
  │              │            ├─────────────────────────>│            │
  │              │            │                  │      │ 6. Similarity
  │              │            │                  │      │ Search Results
  │              │            │<─────────────────────────┤            │
  │              │            │                  │ 7.  │            │
  │              │            │  Rerank Results  │  Chunks
  │              │            │                  │      │            │
  │              │            │ 8. Assemble      │      │            │
  │              │            │ Context Prompt   │      │            │
  │              │            │                  │      │            │
  │              │            │ 9. Generate      │      │            │
  │              │            │ Response         │      │            │
  │              │            ├──────────────────────────────────────>│
  │              │            │                  │      │ 10. Generate
  │              │            │                  │      │    with Context
  │              │            │<──────────────────────────────────────┤
  │              │            │  Response +      │      │            │
  │              │            │  Confidence      │      │            │
  │              │            │                  │      │            │
  │              │            │ 11. Calculate    │      │            │
  │              │            │ Confidence Score │      │            │
  │              │            │                  │      │            │
  │              │            │ 12. Route to     │      │            │
  │              │            │ Approval/Log     │      │            │
  │              │            │                  │      │            │
  │              │ 13. JSON   │                  │      │            │
  │              │ Response   │                  │      │            │
  │              │<───────────┤                  │      │            │
  │              │            │                  │      │            │
  │ 14. Display  │            │                  │      │            │
  │ Results      │            │                  │      │            │
  │<─────────────┤            │                  │      │            │
  │              │            │                  │      │            │
''')
    
    # Approval Workflow Sequence
    add_heading(doc, '5. Approval Workflow Sequence Diagram', 1)
    
    doc.add_paragraph('Human-in-the-loop approval process for uncertain responses:')
    
    add_code_block(doc, '''
System           Confidence    Audit Log    Officer      Frontend
  │              Evaluator        │           │              │
  │                  │            │           │              │
  │ 1. Response   │            │           │              │
  │ Generated     │            │           │              │
  ├────────────┤            │           │              │
  │            │            │           │              │
  │ 2. Calculate            │           │              │
  │ Confidence              │           │              │
  │<────────────┤            │           │              │
  │   Score:    │            │           │              │
  │   75%       │            │           │              │
  │            │            │           │              │
  │ 3. Check    │            │           │              │
  │ Threshold   │            │           │              │
  │ (60% < 75% < 80%)        │           │              │
  │      │      │            │           │              │
  │      └─────┐│            │           │              │
  │            ▼             │           │              │
  │      Route to Manual     │           │              │
  │      Review              │           │              │
  │            │             │           │              │
  │ 4. Log    │             │           │              │
  │ Pending   ├─────────────>│           │              │
  │ Entry     │             │           │              │
  │            │             │ 5. Notify │              │
  │            │             │ Officer   │              │
  │            │             ├──────────>│              │
  │            │             │           │              │
  │            │             │           │ 6. Push     │
  │            │             │           │ Update      │
  │            │             │           ├────────────>│
  │            │             │           │   to Queue  │
  │            │             │           │   List      │
  │            │             │           │              │
  │            │             │           │ 7. Review   │
  │            │             │           │ Answer &    │
  │            │             │           │ Sources     │
  │            │             │           │              │
  │            │             │ 8. Log   │              │
  │            │             │ Review   │              │
  │            │ <──────────────────────┤              │
  │            │             │   Event  │              │
  │            │             │           │              │
  │            │             │           │ 9. Approve/ │
  │            │             │           │ Reject      │
  │            │             │           ├────────────>│
  │            │             │           │  Decision   │
  │            │             │           │              │
  │ 10. Log   │             │           │              │
  │ Decision  │<──────────────────────────────────────┤
  │ (Approved │             │           │              │
  │  with     │             │           │              │
  │  Reviewer)│             │           │              │
  │            │             │           │              │
  │ 11. Update │             │           │              │
  │ Status    │             │           │              │
  │ (Published)             │           │              │
  │            │             │           │              │
  │            │             │ 12. Final│              │
  │            │             │ Log Entry│              │
  │            │             ├─────────>│              │
  │            │             │           │              │
  │            │             │           │ 13. Notify  │
  │            │             │           │ User        │
  │            │             │           ├────────────>│
  │            │             │           │  Update     │
  │            │             │           │   History   │
  │            │             │           │              │
''')
    
    # Data Flow Diagrams
    add_heading(doc, '6. Data Flow Diagrams', 1)
    
    doc.add_paragraph('Document Ingestion Flow:')
    
    add_code_block(doc, '''
Policy Documents
      │
      ▼
┌─────────────────────┐
│ Document Loader     │
│ • Read files        │
│ • Parse content     │
│ • Extract metadata  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Chunking Service    │
│ • Split by size     │
│ • Semantic chunking │
│ • Add source links  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Embeddings          │
│ • Encode chunks     │
│ • Generate vectors  │
│ • 384-dim embedding │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Vector Database     │
│ • Store chunks      │
│ • Index embeddings  │
│ • Enable search     │
└─────────────────────┘
''')
    
    doc.add_paragraph('Query Response Data Flow:')
    
    add_code_block(doc, '''
User Query
    │
    ▼
Embeddings ──────> Vector DB ──────> Ranked Chunks
    │                                      │
    └──────────────────────────────────────┤
                                           │
                                           ▼
                                    Context Assembly
                                           │
                                           ▼
                    [Query + Context] ──> Gemini LLM
                                           │
                                           ▼
                              Response + Confidence Score
                                           │
                    ┌──────────────────────┤
                    ▼                      ▼
                High Confidence       Manual Review
                (≥ 80%)               (60-80%)
                    │                      │
                    ▼                      ▼
                Auto-Approve         Approval Queue
                    │                      │
                    └──────────┬───────────┘
                               ▼
                         Audit Logging
                               │
                               ▼
                        User Notification
''')
    
    # Technology Stack Details
    add_heading(doc, '7. Technology Stack Details', 1)
    
    tech_table = doc.add_table(rows=1, cols=4)
    tech_table.style = 'Light Grid Accent 1'
    
    hdr_cells = tech_table.rows[0].cells
    hdr_cells[0].text = 'Layer'
    hdr_cells[1].text = 'Technology'
    hdr_cells[2].text = 'Version'
    hdr_cells[3].text = 'Purpose'
    
    techs = [
        ('Frontend', 'React', '18.2', 'UI rendering & user interaction'),
        ('Frontend', 'Vite', '4.5', 'Build tool & dev server'),
        ('Frontend', 'CSS3', 'Latest', 'Responsive styling'),
        ('Backend', 'FastAPI', 'Latest', 'REST API framework'),
        ('Backend', 'LangChain', 'Latest', 'RAG orchestration'),
        ('Backend', 'Python', '3.10+', 'Runtime'),
        ('AI/ML', 'Sentence-Transformers', 'all-MiniLM-L6-v2', 'Embeddings (384-dim)'),
        ('AI/ML', 'Google Gemini', 'Latest', 'LLM (response generation)'),
        ('Vector DB', 'Chroma', 'Latest', 'Local vector storage'),
        ('Vector DB', 'Pinecone', 'API', 'Cloud fallback'),
        ('Evaluation', 'RAGAS', 'Latest', 'RAG quality metrics'),
        ('Testing', 'Pytest', 'Latest', 'Unit testing'),
        ('Containerization', 'Docker', 'Latest', 'Container images'),
        ('Orchestration', 'Docker Compose', 'Latest', 'Multi-container setup'),
    ]
    
    for layer, tech, version, purpose in techs:
        row = tech_table.add_row()
        cells = row.cells
        cells[0].text = layer
        cells[1].text = tech
        cells[2].text = version
        cells[3].text = purpose
    
    # API Specifications
    add_heading(doc, '8. API Specifications', 1)
    
    add_heading(doc, '8.1 Query Endpoint', 2)
    
    add_code_block(doc, '''
POST /api/query
Content-Type: application/json

Request Body:
{
  "question": "What is the maximum wire transfer without approval?",
  "jurisdiction": "US",
  "context_length": 5,
  "confidence_threshold": 0.60
}

Response (200 OK):
{
  "query_id": "uuid-123",
  "question": "What is the maximum wire transfer without approval?",
  "answer": "The maximum wire transfer amount without additional approval...",
  "confidence_score": 0.87,
  "status": "auto_approved",
  "citations": [
    {
      "source": "policy_doc_001.txt",
      "chunk_id": "chunk_5",
      "relevance_score": 0.92
    }
  ],
  "context": [
    "Wire Transfer Policy: The standard limit for wire transfers...",
    "Approval Process: Amounts exceeding $50,000 require..."
  ],
  "timestamp": "2026-06-05T17:30:45Z"
}
''')
    
    add_heading(doc, '8.2 Approval Endpoint', 2)
    
    add_code_block(doc, '''
POST /api/approve
Content-Type: application/json

Request Body:
{
  "query_id": "uuid-123",
  "decision": "approved",
  "reviewer": "john.doe@company.com",
  "reasoning": "Answer accurately reflects policy documents"
}

Response (200 OK):
{
  "query_id": "uuid-123",
  "status": "published",
  "approval_timestamp": "2026-06-05T17:35:22Z",
  "reviewer": "john.doe@company.com"
}
''')
    
    add_heading(doc, '8.3 Audit Log Endpoint', 2)
    
    add_code_block(doc, '''
GET /api/audit/logs?from_date=2026-06-01&to_date=2026-06-05

Response (200 OK):
{
  "total": 150,
  "queries": [
    {
      "query_id": "uuid-123",
      "question": "What is the maximum wire transfer without approval?",
      "status": "published",
      "confidence_score": 0.87,
      "auto_approved": true,
      "submitted_at": "2026-06-05T17:30:45Z",
      "approved_at": "2026-06-05T17:30:50Z",
      "reviewer": "system"
    }
  ]
}
''')
    
    # Database Schema
    add_heading(doc, '9. Data Storage Models', 1)
    
    add_heading(doc, '9.1 Document Chunks (Chroma)', 2)
    
    add_code_block(doc, '''
Collection: "compliance-policies"

Document Schema:
{
  "id": "chunk_uuid_123",
  "content": "Wire Transfer Policy: The maximum amount...",
  "source_file": "policy_doc_001.txt",
  "chunk_index": 5,
  "metadata": {
    "source_title": "Wire Transfer Policy",
    "jurisdiction": "US",
    "created_date": "2026-01-15",
    "last_updated": "2026-05-20"
  },
  "embedding": [0.123, 0.456, ...] // 384 dimensions
}
''')
    
    add_heading(doc, '9.2 Query Audit Trail (JSON File)', 2)
    
    add_code_block(doc, '''
File: audit_logs.json

Entry Schema:
{
  "query_id": "uuid-123",
  "timestamp": "2026-06-05T17:30:45Z",
  "query_text": "What is the maximum wire transfer without approval?",
  "jurisdiction": "US",
  "response": {
    "answer": "...",
    "confidence_score": 0.87,
    "retrieved_chunks": 3,
    "chunk_ids": ["chunk_5", "chunk_12", "chunk_18"]
  },
  "approval": {
    "status": "auto_approved",
    "auto_approved": true,
    "confidence_threshold": 0.80,
    "reviewer": "system",
    "approval_timestamp": "2026-06-05T17:30:50Z"
  }
}
''')
    
    # Error Handling
    add_heading(doc, '10. Error Handling & Resilience', 1)
    
    add_heading(doc, '10.1 Fault Tolerance Strategy', 2)
    
    doc.add_paragraph('Multi-tier fallback approach:')
    
    add_code_block(doc, '''
Tier 1: Primary (Chroma Vector DB)
    │
    ├─ Status OK? ──> Use Chroma
    │
    └─ Error? ──> Tier 2

Tier 2: Secondary (Pinecone)
    │
    ├─ Status OK? ──> Use Pinecone
    │
    └─ Error? ──> Tier 3

Tier 3: Tertiary (Mock DB)
    │
    └─> Use cached responses
         Return graceful error to user
''')
    
    add_heading(doc, '10.2 Error Codes & Handling', 2)
    
    error_table = doc.add_table(rows=1, cols=4)
    error_table.style = 'Light Grid Accent 1'
    
    hdr = error_table.rows[0].cells
    hdr[0].text = 'Code'
    hdr[1].text = 'Error'
    hdr[2].text = 'Handling'
    hdr[3].text = 'Fallback'
    
    errors = [
        ('400', 'Invalid Query', 'Return error message', 'N/A'),
        ('503', 'Vector DB Down', 'Try Pinecone', 'Mock DB'),
        ('429', 'Rate Limited', 'Queue request', 'Cache result'),
        ('500', 'LLM Error', 'Retry (3x)', 'Cached answer'),
        ('504', 'Timeout', 'Fail safely', 'Partial results'),
    ]
    
    for code, error, handling, fallback in errors:
        row = error_table.add_row()
        cells = row.cells
        cells[0].text = code
        cells[1].text = error
        cells[2].text = handling
        cells[3].text = fallback
    
    # Save the document
    doc.save('Compliance_Knowledge_Agent_Technical_Design.docx')
    print('✓ Technical Design Document created: Compliance_Knowledge_Agent_Technical_Design.docx')

if __name__ == '__main__':
    create_technical_design_document()
