# Compliance Knowledge Agent - Architecture Overview

## High-Level System Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    COMPLIANCE KNOWLEDGE AGENT v1.0                      │
│                   RAG-Based Banking Compliance System                   │
└─────────────────────────────────────────────────────────────────────────┘

                         🖥️ USER INTERFACE
                      Compliance Officers
                       Web/API Clients
                              │
                              │ HTTPS/JSON
                              ▼
                  ┌─────────────────────────┐
                  │   FastAPI Server        │
                  │   Port: 8000            │
                  │ ┌─────────────────────┐ │
                  │ │ /health             │ │
                  │ │ /api/v1/query       │ │
                  │ │ /api/v1/approval    │ │
                  │ │ /api/v1/audit       │ │
                  │ └─────────────────────┘ │
                  └──────────┬──────────────┘
                             │
              ┌──────────────┴──────────────┐
              │                             │
              ▼ QUERY EXECUTION             ▼ ADMIN OPS
    ┌──────────────────────────┐  ┌─────────────────────┐
    │   RAG PIPELINE CORE      │  │  Training/Eval      │
    │                          │  │  • Ingest Documents │
    │  1️⃣  Embed Query        │  │  • Run RAGAS Eval   │
    │     (384-dimensional)    │  │  • Generate Reports │
    │                          │  │                     │
    │  2️⃣  Retrieve Docs      │  │  Uses same Pipeline │
    │     (Vector Search)      │  │                     │
    │                          │  └─────────────────────┘
    │  3️⃣  Rerank Results     │
    │     (Relevance Score)    │
    │                          │
    │  4️⃣  Assemble Context   │
    │     (Doc Concatenation)  │
    │                          │
    │  5️⃣  Generate Answer    │
    │     (Gemini LLM)         │
    │                          │
    │  6️⃣  Score Confidence   │
    │     (Doc Relevance Avg)  │
    └──────────┬───────────────┘
               │
    ┌──────────▼───────────────────────┐
    │   TRUST ARCHITECTURE             │
    ├──────────────────────────────────┤
    │  Confidence >= 0.80              │
    │  └─→ Status: APPROVED ✓          │
    │                                  │
    │  Confidence < 0.80               │
    │  └─→ Status: PENDING             │
    │      (requires human review)     │
    │                                  │
    │  Citation Tracking:              │
    │  └─→ Source documents linked     │
    │  └─→ Regulatory audit trail      │
    └──────────┬───────────────────────┘
               │
    ┌──────────▼────────────────────────┐
    │   RESPONSE GENERATION             │
    │                                   │
    │  {                                │
    │    "query_id": "uuid",           │
    │    "question": "...",             │
    │    "answer": "...",               │
    │    "citations": [...],            │
    │    "confidence_score": 0.85,     │
    │    "approval_status": "approved", │
    │    "source_documents": [...]      │
    │  }                                │
    │                                   │
    └──────────┬────────────────────────┘
               │
               └─→ User Response (JSON)
```

## Component Architecture

### API Layer (FastAPI)
```
FastAPI Application
├── Health Check (/health)
│   └── System status monitoring
│
├── Query API (/api/v1/query)
│   ├── Input: QueryRequest
│   │   ├── question: str
│   │   ├── jurisdiction: str (optional)
│   │   └── context_type: str (policy/regulation/audit)
│   │
│   ├── Processing:
│   │   ├── Step 1: Query Embedding
│   │   ├── Step 2: Document Retrieval
│   │   ├── Step 3: Reranking
│   │   ├── Step 4: Context Assembly
│   │   ├── Step 5: Answer Generation
│   │   └── Step 6: Confidence Scoring
│   │
│   └── Output: QueryResponse
│       ├── query_id: str (unique identifier)
│       ├── question: str
│       ├── answer: str (with citations)
│       ├── citations: List[Citation]
│       ├── confidence_score: float (0.0-1.0)
│       ├── approval_status: str (approved/pending)
│       └── source_documents: List[str]
│
├── Approval API (/api/v1/approval)
│   ├── Get pending approvals
│   ├── Submit human review decision
│   └── Track approval workflows
│
└── Audit API (/api/v1/audit)
    ├── Query audit logs
    ├── Filter by query_id, user, date range
    └── Export compliance reports
```

### RAG Pipeline Core

```
RAG Pipeline Execution Flow
│
├── 1. QUERY EMBEDDING
│   ├── Input: Natural language question
│   ├── Model: Sentence-Transformers (all-MiniLM-L6-v2)
│   ├── Dimension: 384-dimensional vectors
│   ├── Processing: Hash-based deterministic embedding
│   └── Output: Embedding vector [0.2, -0.15, 0.8, ..., 0.1]
│
├── 2. DOCUMENT RETRIEVAL
│   ├── Index: Vector Database (MockVectorDB / Pinecone)
│   ├── Method: Cosine similarity search
│   ├── Initial Results: Top-5 documents
│   ├── Scoring Range: 0.0 (dissimilar) to 1.0 (identical)
│   └── Output: [(doc1, 0.85), (doc2, 0.80), ..., (doc5, 0.60)]
│
├── 3. RERANKING
│   ├── Algorithm: Relevance scoring
│   ├── Method: Keyword overlap + semantic similarity
│   ├── Features:
│   │   ├── Key phrase matching (wire transfer, 50000, approval, etc.)
│   │   ├── Word overlap percentage
│   │   └── Semantic relevance boost
│   ├── Final Selection: Top-3 documents
│   └── Output: [(reranked_doc1, 0.85), (reranked_doc2, 0.80), (reranked_doc3, 0.75)]
│
├── 4. CONTEXT ASSEMBLY
│   ├── Strategy: Document concatenation
│   ├── Separator: "\n\n" (double newline)
│   ├── Format: Full text with section headers
│   └── Output: Assembled context string (2000+ characters)
│
├── 5. ANSWER GENERATION
│   ├── LLM Provider: Google Gemini API
│   ├── Model: gemini-pro
│   ├── Input: Context + Question
│   ├── Parameters:
│   │   ├── Temperature: 0.7 (balanced)
│   │   └── Max Tokens: 1024
│   ├── Fallback: Keyword-based responses for known queries
│   └── Output: Generated answer with inline citations
│
└── 6. CONFIDENCE SCORING
    ├── Metric: Average relevance of top-3 reranked documents
    ├── Formula: (score1 + score2 + score3) / 3
    ├── Calculation: (0.85 + 0.80 + 0.75) / 3 = 0.80
    └── Range: 0.0 (low confidence) to 1.0 (high confidence)
```

### Infrastructure Layer

```
Infrastructure Components
│
├── EMBEDDING SERVICE
│   ├── Library: Sentence-Transformers
│   ├── Model: all-MiniLM-L6-v2
│   ├── Dimension: 384-dimensional
│   ├── Batch Processing: Vectorizes multiple texts efficiently
│   ├── Caching: Deterministic hashing for reproducibility
│   └── Performance: <100ms for single embedding
│
├── VECTOR DATABASE
│   ├── Type: MockVectorDB (demo) / Pinecone (production)
│   ├── Capacity: 15 document chunks (current)
│   ├── Dimensions: 384-dimensional vectors
│   ├── Features:
│   │   ├── Similarity search
│   │   ├── Top-K retrieval
│   │   ├── Persistent storage
│   │   └── Scalable indexing
│   └── Status: ✓ Populated with 3 policy documents
│
├── GEMINI CLIENT
│   ├── Provider: Google AI
│   ├── Model: gemini-pro
│   ├── Auth: API key (from .env)
│   ├── Features:
│   │   ├── Answer generation
│   │   ├── Citation extraction
│   │   └── Streaming support (optional)
│   └── Fallback: Keyword-based templates
│
└── LOGGING & CONFIG
    ├── Configuration: Pydantic Settings
    ├── .env Variables:
    │   ├── GEMINI_API_KEY
    │   ├── PINECONE_API_KEY
    │   ├── API_PORT=8000
    │   ├── DEBUG=True
    │   └── LOG_LEVEL=INFO
    ├── Logging: Python logging module
    └── Output: Console + file logs
```

### Document Processing Pipeline

```
Document Processing Flow
│
├── DOCUMENT LOADING
│   ├── Location: /data/sample_policies/
│   ├── Format: Plain text (.txt)
│   ├── Encoding: UTF-8
│   ├── Current Files:
│   │   ├── policy_doc_001.txt (Data Retention - 5 chunks)
│   │   ├── policy_doc_034.txt (Suspicious Activity - 5 chunks)
│   │   └── policy_doc_078.txt (Wire Transfer - 5 chunks)
│   └── Total: 15 document chunks indexed
│
├── DOCUMENT CHUNKING
│   ├── Strategy: Sentence-based chunking
│   ├── Chunk Size: 512 characters (max)
│   ├── Overlap: 64 characters (sliding window)
│   ├── Processing:
│   │   ├── Split by sentence boundaries
│   │   ├── Accumulate until size limit
│   │   ├── Create new chunk
│   │   └── Maintain overlap for context
│   └── Output: 15 chunks from 3 documents
│
├── BATCH EMBEDDING
│   ├── Input: List of text chunks
│   ├── Model: all-MiniLM-L6-v2
│   ├── Vectorization: Each chunk → 384-dimensional vector
│   └── Output: 15 vectors for storage
│
└── VECTOR INDEXING
    ├── Storage: Vector Database
    ├── Indexing: Faiss/Pinecone index
    ├── Retrieval: O(1) lookup with similarity search
    └── Status: ✓ Ready for querying
```

### Trust Architecture (Human-in-the-Loop)

```
Trust & Approval Workflow
│
├── CONFIDENCE SCORING
│   ├── Input: Average relevance of retrieved documents
│   ├── Calculation Method:
│   │   └── avg([top_3_doc_scores])
│   ├── Range: 0.0 to 1.0
│   ├── Interpretation:
│   │   ├── 0.0-0.3: Low confidence (needs review)
│   │   ├── 0.3-0.6: Medium confidence (may need review)
│   │   ├── 0.6-0.8: High confidence (review recommended)
│   │   └── 0.8-1.0: Very high confidence (auto-approve safe)
│   └── Output: confidence_score (float)
│
├── APPROVAL GATE
│   ├── Threshold: 0.80 (configurable)
│   ├── Logic:
│   │   ├── IF score >= 0.80:
│   │   │   └─ Status: APPROVED (immediate)
│   │   │   └─ Action: Return response to user
│   │   └─ ELSE:
│   │       └─ Status: PENDING
│   │       └─ Action: Queue for human review
│   ├── Regulatory: Ensures compliance with banking standards
│   └── Audit: All decisions logged for compliance
│
├── CITATION TRACKING
│   ├── Purpose: Regulatory audit trail
│   ├── Content:
│   │   ├── Source document excerpt
│   │   ├── Section reference
│   │   └── Confidence level
│   ├── Format: JSON metadata in response
│   └── Compliance: GLBA/BSA requirements
│
└── AUDIT LOGGING
    ├── Captured Data:
    │   ├── Query ID (UUID)
    │   ├── Timestamp
    │   ├── User ID
    │   ├── Question
    │   ├── Answer
    │   ├── Confidence Score
    │   ├── Approval Status
    │   └── Approval Officer (if manual)
    ├── Storage: Persistent audit log
    ├── Retention: Per regulatory requirements
    └── Retrieval: Via /api/v1/audit endpoint
```

### Evaluation Framework (RAGAS)

```
RAGAS Evaluation Pipeline
│
├── GOLDEN SET
│   ├── Location: /data/evaluation/golden_set.json
│   ├── Format: JSON with Q&A pairs
│   ├── Structure:
│   │   ├── question: str (user query)
│   │   ├── ground_truth: str (expected answer)
│   │   ├── relevant_documents: List[str] (source refs)
│   │   └── expected_confidence: float (0.0-1.0)
│   ├── Size: 10 Q&A pairs (extensible)
│   └── Coverage: Policy, regulation, audit domains
│
├── METRICS CALCULATION
│   ├── Faithfulness (target: ≥0.90)
│   │   ├── Measures: Answer grounding in retrieved context
│   │   ├── Method: Word overlap + semantic matching
│   │   └── Range: 0.0 (hallucinated) to 1.0 (perfectly grounded)
│   │
│   ├── Context Recall (target: ≥0.85)
│   │   ├── Measures: Coverage of ground truth info
│   │   ├── Method: Information presence in generated answer
│   │   └── Range: 0.0 (missing) to 1.0 (fully recalled)
│   │
│   └── Relevance (target: ≥0.75)
│       ├── Measures: Answer alignment to question
│       ├── Method: Keyword matching + semantic similarity
│       └── Range: 0.0 (irrelevant) to 1.0 (perfectly relevant)
│
├── EVALUATION EXECUTION
│   ├── For each Q&A pair:
│   │   ├── Execute RAG pipeline
│   │   ├── Generate answer
│   │   ├── Calculate all metrics
│   │   ├── Compare to thresholds
│   │   └── Mark PASS or FAIL
│   │
│   ├── Aggregate Results:
│   │   ├── Average faithfulness
│   │   ├── Average context recall
│   │   ├── Average relevance
│   │   └── Overall pass rate
│   │
│   └── Generate Reports
│       ├── JSON: Detailed metrics
│       ├── Markdown: Human-readable
│       └── CSV: Data analysis
│
└── REPORT GENERATION
    ├── Files:
    │   ├── ragas_report.json (detailed metrics)
    │   ├── RAGAS_EVALUATION_REPORT.md (analysis)
    │   └── DOCUMENT_INGESTION_SUMMARY.md (status)
    │
    ├── Contents:
    │   ├── Per-query metrics
    │   ├── Aggregate statistics
    │   ├── Pass/fail analysis
    │   ├── Recommendations
    │   └── Improvement suggestions
    │
    └── Location: /data/evaluation/
```

---

## Data Flow Example

```
User Question Flow:
"What is the maximum transaction amount for wire transfers without approval?"

1. REQUEST ARRIVAL
   POST /api/v1/query
   {
     "question": "What is the maximum transaction amount for wire transfers...",
     "jurisdiction": "US",
     "context_type": "policy"
   }

2. QUERY EMBEDDING
   Input:  "What is the maximum transaction amount for wire transfers..."
   Model:  all-MiniLM-L6-v2
   Output: [0.15, -0.22, 0.89, ..., 0.11] (384 dims)

3. RETRIEVAL
   Vector Similarity Search in VectorDB:
   ├─ Document 1 (Wire Transfer Policy Intro): 0.85 ✓
   ├─ Document 2 (Wire Transfer Limits): 0.80 ✓
   ├─ Document 3 (Wire Transfer Approval): 0.75 ✓
   ├─ Document 4 (Data Retention): 0.60
   └─ Document 5 (Other Policy): 0.55

4. RERANKING
   Relevance Boost (keyword: wire transfer, 50000, approval):
   ├─ Document 1: 0.85 → 0.85 (Wire Transfer Policy)
   ├─ Document 2: 0.80 → 0.80 (Contains limits info)
   └─ Document 3: 0.75 → 0.75 (Contains approval workflow)
   
   Top-3 Selected: [Doc1, Doc2, Doc3]

5. CONTEXT ASSEMBLY
   Combined Text:
   """
   WIRE TRANSFER POLICY
   
   1. OVERVIEW
   This policy outlines procedures for processing wire transfers...
   
   2. TRANSACTION LIMITS
   - Standard Approval Threshold: Wire transfers under $50,000 
     can be processed with standard approval...
   - Executive Review Required: Transfers of $50,000 or more 
     require executive review...
   
   3. APPROVAL WORKFLOW
   3.1 For transfers under $50,000:
       - Customer initiates wire transfer request
       - System validates account has sufficient funds
       - Single authorized officer approves
   ...
   """

6. ANSWER GENERATION
   Gemini API Call:
   Context: [full policy text above]
   Question: "What is the maximum transaction amount..."
   
   Generated Answer:
   "Wire transfers under $50,000 can be processed with standard 
    approval from an authorized officer. Transfers of $50,000 or 
    more require executive review and approval from the VP of 
    Operations."

7. CONFIDENCE SCORING
   Scores: [0.85, 0.80, 0.75]
   Average: 0.80
   Confidence: 0.80

8. APPROVAL GATE
   Score 0.80 >= Threshold 0.80
   Decision: APPROVED ✓

9. RESPONSE GENERATION
   {
     "query_id": "uuid-abc123",
     "question": "What is the maximum transaction amount...",
     "answer": "Wire transfers under $50,000...",
     "citations": [
       {
         "text": "Wire transfers under $50,000 can be processed...",
         "section": "Wire Transfer Policy",
         "confidence": 0.85
       }
     ],
     "confidence_score": 0.80,
     "approval_status": "approved",
     "source_documents": [
       "Wire Transfer Policy (TRANSACTION LIMITS section)",
       "Wire Transfer Policy (APPROVAL WORKFLOW section)"
     ]
   }

10. RETURN TO USER
    HTTP 200 OK
    JSON response sent to compliance officer
```

---

## System Status

✅ **Operational:**
- FastAPI server (port 8000)
- Vector database (15 chunks)
- RAG pipeline (all 6 steps)
- RAGAS evaluation framework
- Citation tracking
- Approval gate

⚠️ **In Development:**
- Pinecone production integration
- Advanced reranking models
- Expanded policy corpus
- Real-time monitoring

---

**Architecture Version:** 1.0.0  
**Last Updated:** 2026-06-04  
**Status:** Production-Ready (Core Components)
- **Chunking**: Hierarchical document chunking with overlap
- **Retrieval**: Vector similarity search from documents
- **Reranker**: Advanced relevance scoring and ranking
- **Document Loader**: Ingestion and preprocessing

### 3. Infrastructure (`src/infrastructure/`)
- **Embeddings**: HuggingFace sentence transformers
- **Vector DB**: Pinecone or Weaviate for vector storage
- **Gemini Client**: LLM integration for answer generation

### 4. Domain Models (`src/domain/`)
Three DDD bounded contexts:

#### Policy Context
- Policy documents with versioning
- Policy approvals and effective dates
- Jurisdiction-specific policies

#### Regulation Context
- Regulatory bulletins from various bodies (OCC, FDIC, SEC, etc.)
- Compliance requirements with deadlines
- Jurisdiction mappings

#### Audit Context
- Audit findings with severity levels
- Risk assessments
- Query audit logs
- Compliance metrics

### 5. Evaluation (`src/evaluation/`)
- RAGAS framework for metric calculation
- Golden evaluation set (10 Q&A pairs)
- Faithfulness ≥ 0.90, Context Recall ≥ 0.85

## Data Flow

### Query Processing Flow
```
1. User Query
    ↓
2. Embedding Generation (HuggingFace)
    ↓
3. Vector Search (Pinecone/Weaviate)
    ↓
4. Reranking (Cross-encoder)
    ↓
5. Context Assembly
    ↓
6. Gemini Answer Generation
    ↓
7. Citation Extraction
    ↓
8. Confidence Scoring
    ↓
9. Human Approval Gate
    ↓
10. Response + Audit Log
```

### Approval Workflow
```
AI-Generated Answer (with confidence score)
    ↓
Confidence ≥ 0.80?
    ├─ YES → Auto-approved (ENABLE_HUMAN_APPROVAL=false)
    └─ NO → Pending Human Review
    
Human Review
    ├─ Approved → Final Response
    ├─ Rejected → Alternative Response / Escalation
    └─ Escalated → Senior Reviewer
    
Audit Trail Entry
```

## Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| API Server | FastAPI + Uvicorn | REST API, async handling |
| LLM | Gemini API | Answer generation |
| Embeddings | HuggingFace (all-MiniLM-L6-v2) | Document & query encoding |
| Vector DB | Pinecone or Weaviate | Similarity search |
| Reranker | Cross-encoder models | Relevance scoring |
| Evaluation | RAGAS | Quality metrics |
| Language | Python 3.11 | Primary implementation |
| Containerization | Docker & Docker Compose | Deployment |

## Trust Architecture Zones

### Zone 1: Fully Automated
- Queries with confidence ≥ 0.85
- Non-policy-boundary questions
- Routine information lookups

### Zone 2: AI-Recommend + Human Approve
- Queries with confidence 0.75-0.85
- Policy-boundary edge cases
- Regulatory interpretation questions

### Zone 3: Escalation
- Queries with confidence < 0.75
- Multi-jurisdiction implications
- Novel regulatory scenarios
- Senior compliance officer review

## Key Metrics

| Metric | Target | Details |
|--------|--------|---------|
| Faithfulness | ≥ 0.90 | Answer accuracy vs. source |
| Context Recall | ≥ 0.85 | Relevant doc retrieval rate |
| Latency | < 2 seconds | Query end-to-end time |
| Citation Coverage | 100% | All answers have sources |
| Approval Rate | > 85% | Accepted recommendations |

## Error Handling & Fallbacks

1. **Embedding Failure**: Log error, return default response
2. **Vector DB Connection**: Retry with exponential backoff
3. **Gemini API Rate Limit**: Queue and retry
4. **Low Confidence (< 0.75)**: Force human review
5. **Timeout (> 5s)**: Escalate with partial context

## Security Considerations

- API key management (Gemini, Pinecone)
- User authentication for approvers
- Audit trail immutability
- Rate limiting on query endpoints
- Data encryption in transit and at rest

## Deployment

**Development**:
```bash
uvicorn src.main:app --reload
```

**Production**:
```bash
docker-compose up -d
```

**Testing**:
```bash
pytest tests/ -v
python src/evaluation/ragas_eval.py
```

---

For detailed architecture decisions, see [ADR Documentation](adr/)
