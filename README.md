# Compliance Knowledge Agent

A Banking & Financial Services RAG system for compliance officers to query policy corpus with high faithfulness and regulatory safety. Built with FastAPI, LangChain, Chroma vector database, and a modern React UI.

## 🎯 Project Overview

The Compliance Knowledge Agent is an intelligent system designed to help compliance officers quickly access policy information with confidence. It combines:

- **RAG Pipeline** - Retrieval-Augmented Generation for accurate, cited answers
- **Chroma Vector Database** - Local, persistent vector storage with no external dependencies
- **LLM Integration** - Google Gemini for natural language responses
- **Trust Architecture** - Human-in-the-loop approval gates with confidence thresholds
- **Audit Trail** - Complete logging of all queries and approvals
- **Web UI** - Modern React interface for easy interaction

## ✨ Key Features

### 🔍 Smart Query Interface
- Natural language compliance questions
- Jurisdiction filtering (US, EU, UK, APAC)
- Example questions for quick start
- Real-time query processing

### 📊 High-Fidelity Responses
- Confidence scoring (0-100%)
- Citation tracking with source documents
- Retrieved document context
- RAGAS evaluation framework (target: ≥0.90 faithfulness)

### ✓ Human-in-the-Loop Approval
- Auto-approve when confidence ≥ 80%
- Manual review for uncertain answers
- Approval checklist for compliance verification
- One-click approve/reject workflow

### 📋 Complete Audit Log
- Query history with timestamps
- Approval decisions and reviewers
- Statistics dashboard
- Searchable and expandable records

### 🔐 Enterprise Ready
- Multi-tier fallback system (Chroma → Pinecone → Mock)
- Graceful degradation
- No external network dependencies for Chroma
- Secure credential management

## 🏗️ System Architecture

```
┌─────────────────────────────────────┐
│   React Frontend (Port 3000)        │
│   - Query Interface                 │
│   - Results Display                 │
│   - Approval Workflow               │
│   - Audit Log                       │
└────────────┬────────────────────────┘
             │ HTTP/JSON
             │
             ▼
┌─────────────────────────────────────┐
│   FastAPI Backend (Port 8000)       │
│   - RAG Pipeline                    │
│   - Chroma Vector DB                │
│   - Query Processing                │
│   - Approval Management             │
└────────────┬────────────────────────┘
             │
             ▼
┌─────────────────────────────────────┐
│   Chroma Vector Database            │
│   - Policy Documents                │
│   - Document Embeddings             │
│   - Similarity Search               │
└─────────────────────────────────────┘
```

### Domain-Driven Design (DDD)

Three bounded contexts:
- **Policy Context**: Internal policy documents, versioning, approval workflows
- **Regulation Context**: Regulatory bulletins, jurisdiction tracking, compliance mappings
- **Audit Context**: Audit findings, risk assessment, remediation tracking

## 🛠️ Technology Stack

### Backend
- **Framework**: FastAPI
- **Vector DB**: Chroma (with Pinecone fallback)
- **LLM**: Google Gemini API
- **Embeddings**: Sentence-Transformers (all-MiniLM-L6-v2, 384-dim)
- **RAG Framework**: LangChain
- **Evaluation**: RAGAS
- **Language**: Python 3.10+

### Frontend
- **Framework**: React 18.2
- **Build Tool**: Vite 4.5
- **Styling**: Modern CSS (responsive, animations)
- **Architecture**: Component-based with hooks

### Infrastructure
- **Local Persistence**: Chroma (./chroma_db/)
- **Configuration**: Environment variables (.env)
- **Logging**: Structured logging with timestamps

## 📋 Prerequisites

- **Python** 3.10 or higher
- **Node.js** 16 or higher
- **npm** or yarn
- **Google Gemini API** key (free tier available)

## 🚀 Quick Start (5 Minutes)

### Terminal 1: Start Backend

```bash
cd c:\Users\1000024511\Desktop\compliance-knowledge-agent

# Install dependencies
pip install -r requirements.txt

# Ingest documents into vector DB
python train.py

# Start FastAPI server
$env:PYTHONPATH="C:\Users\1000024511\Desktop\compliance-knowledge-agent"
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected Output:**
```
✓ Using Chroma vector database
INFO:     Uvicorn running on http://0.0.0.0:8000
Application startup complete.
```

### Terminal 2: Start Frontend

```bash
cd c:\Users\1000024511\Desktop\compliance-knowledge-agent\frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

**Expected Output:**
```
VITE v4.5.14  ready in 675 ms
➜  Local:   http://localhost:3000/
```

### Browser

Open: **http://localhost:3000**

## 📖 Usage

### Querying Compliance Information

1. **Navigate to Query Tab** - Enter your compliance question
2. **Submit Query** - Click "Search Knowledge Base"
3. **Review Results** - Answer appears with confidence score and citations
4. **Approve if Needed** - If confidence < 80%, review and approve in Approval tab
5. **Check Audit Log** - View query history and decisions

### Example Questions

- "What is the maximum wire transfer amount without approval?"
- "What are the data retention policies for customer records?"
- "How should suspicious activity be reported?"
- "What are the KYC requirements for corporate accounts?"
- "How often must compliance training be completed?"

## 🧪 Testing

### Backend Tests

```bash
# Quick RAG pipeline test
python test_rag.py

# Run all tests
python -m pytest tests/ -v

# Specific test module
python -m pytest tests/test_domain_models.py -v
```

### RAGAS Evaluation

```bash
# Evaluate on 10 golden Q&A pairs
python evaluate_ragas.py
```

**Target Metrics:**
- Faithfulness ≥ 0.90
- Answer Relevancy ≥ 0.85
- Context Recall ≥ 0.80

## 📁 Project Structure

```
compliance-knowledge-agent/
├── frontend/                          # React UI (Port 3000)
│   ├── src/
│   │   ├── components/               # 5 React components
│   │   │   ├── Header.jsx
│   │   │   ├── QueryInterface.jsx
│   │   │   ├── ResultsDisplay.jsx
│   │   │   ├── ApprovalGate.jsx
│   │   │   └── AuditLog.jsx
│   │   ├── styles/                   # 6 CSS files
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js               # Proxy to :8000
│   ├── package.json
│   └── README.md
│
├── src/                              # Python Backend (Port 8000)
│   ├── api/                         # REST API endpoints
│   │   ├── query.py                 # Query endpoint
│   │   ├── approval.py              # Approval workflow
│   │   └── audit.py                 # Audit log
│   ├── core/                        # Configuration & logging
│   │   ├── config.py                # Environment settings
│   │   ├── logger.py                # Structured logging
│   │   └── security.py              # Security settings
│   ├── domain/                      # Business logic (DDD)
│   │   ├── policy.py                # Policy domain model
│   │   ├── audit.py                 # Audit domain model
│   │   └── regulation.py            # Regulation domain model
│   ├── infrastructure/              # External integrations
│   │   ├── vector_db.py             # Chroma/Pinecone client
│   │   ├── gemini_client.py         # Gemini API client
│   │   └── embeddings.py            # Embedding model
│   ├── rag/                         # RAG pipeline
│   │   ├── retrieval.py             # Document retrieval
│   │   ├── document_loader.py       # Policy loading
│   │   ├── chunking.py              # Document chunking
│   │   └── reranker.py              # Result reranking
│   ├── evaluation/                  # RAGAS evaluation
│   │   └── ragas_eval.py
│   └── main.py                      # FastAPI app entry point
│
├── data/                            # Data directory
│   ├── sample_policies/             # Policy documents
│   │   └── sample_policies.py       # Synthetic policies
│   └── evaluation/                  # RAGAS golden set
│       └── golden_set.json          # 10 Q&A pairs for evaluation
│
├── tests/                           # Test suite
│   ├── test_rag_pipeline.py
│   ├── test_api_integration.py
│   └── test_domain_models.py
│
├── docs/                            # Documentation
│   ├── architecture.md              # System architecture
│   ├── failure_modes.md             # Failure mode register
│   ├── trust_canvas.md              # Trust boundary canvas
│   └── adr/                         # Architecture decision records
│       └── index.md
│
├── chroma_db/                       # Vector DB storage (auto-created)
├── .env                             # Configuration (secrets)
├── requirements.txt                 # Python dependencies
├── docker-compose.yml               # Docker setup
├── Dockerfile                       # Container image
├── conftest.py                      # Pytest configuration
├── train.py                         # Document ingestion script
├── test_rag.py                      # Quick test script
├── evaluate_ragas.py                # RAGAS evaluation script
├── FULL_STACK_SETUP.md              # Complete setup guide
├── PINECONE_INTEGRATION.md          # Pinecone reference
└── README.md                        # This file
```

## 🔐 Trust Architecture

### Confidence Thresholds
- **≥ 0.80 (80%)**: Automatic approval ✅
- **0.60 - 0.80**: Pending manual review ⏳
- **< 0.60**: Requires approval ❌

### Approval Workflow
1. System generates response with confidence score
2. If confidence ≥ 0.80: Auto-approved with audit log entry
3. If confidence < 0.80: Routed to approval queue
4. Compliance officer reviews answer and sources
5. Officer approves or rejects with reasoning
6. Decision logged to audit trail

## 📊 Evaluation Metrics

The system uses RAGAS (RAG Assessment) framework with a golden set of 10 Q&A pairs:

| Metric | Target | Purpose |
|--------|--------|---------|
| **Faithfulness** | ≥ 0.90 | Answers grounded in retrieved documents |
| **Answer Relevancy** | ≥ 0.85 | Answers directly address questions |
| **Context Recall** | ≥ 0.80 | All relevant documents retrieved |
| **Context Precision** | ≥ 0.75 | Retrieved documents are relevant |

## 🛡️ Failure Modes

See [docs/failure_modes.md](docs/failure_modes.md) for mitigation strategies:

1. Vector DB unavailable → Fallback to Pinecone → Use mock DB
2. LLM API errors → Cached responses → Graceful error messages
3. Malformed documents → Validation in chunking → Skip invalid chunks
4. High latency queries → Result caching → Timeout handling
5. Citation errors → Confidence reduction → Manual review required

## 🌐 Deployment

### Development

```bash
# Terminal 1
$env:PYTHONPATH="..."; python -m uvicorn src.main:app --reload --port 8000

# Terminal 2
cd frontend && npm run dev
```

### Docker

```bash
docker-compose up --build
```

### Production Build

**Frontend:**
```bash
cd frontend
npm run build
# Output in dist/ - deploy to web server
```

**Backend:**
```bash
# Use gunicorn for production
gunicorn -w 4 -b 0.0.0.0:8000 src.main:app
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file:

```env
# Gemini API
GEMINI_API_KEY=your_key_here
GEMINI_MODEL=gemini-pro

# Vector DB
VECTOR_DB_TYPE=chroma
CHROMA_PERSIST_DIR=./chroma_db
CHROMA_INDEX_NAME=compliance-policies

# Trust Architecture
CONFIDENCE_AUTO_APPROVE_THRESHOLD=0.80
CONFIDENCE_PENDING_THRESHOLD=0.60

# Logging
LOG_LEVEL=INFO
LOG_FILE=compliance-agent.log
```

## 📚 Documentation

- **[FULL_STACK_SETUP.md](FULL_STACK_SETUP.md)** - Complete backend + frontend setup
- **[frontend/README.md](frontend/README.md)** - Frontend documentation
- **[frontend/QUICKSTART.md](frontend/QUICKSTART.md)** - 5-minute quick start
- **[docs/architecture.md](docs/architecture.md)** - System architecture
- **[docs/trust_canvas.md](docs/trust_canvas.md)** - Trust boundary analysis
- **[docs/failure_modes.md](docs/failure_modes.md)** - Failure mode register
- **[PINECONE_INTEGRATION.md](PINECONE_INTEGRATION.md)** - Pinecone alternative

## 🐛 Troubleshooting

### Backend Issues

**Chroma Database Errors**
```bash
# Reingest documents
python train.py
```

**No Documents Retrieved**
- Run `python train.py` to populate vector DB
- Verify 15 document chunks ingested
- Check embeddings created

### Frontend Issues

**Cannot Connect to Backend**
1. Verify backend: `curl http://localhost:8000/health`
2. Check proxy in `frontend/vite.config.js`
3. Review browser console for errors

**npm Dependencies**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

## 🧪 Development Workflow

### Making Changes

**Backend:**
- Edit files in `src/`
- Auto-reloads with `--reload` flag
- Run tests: `python -m pytest tests/`

**Frontend:**
- Edit files in `frontend/src/`
- Vite hot-reloads automatically
- Check browser console for errors

### Testing

```bash
# Unit tests
python -m pytest tests/ -v

# RAG pipeline test
python test_rag.py

# RAGAS evaluation
python evaluate_ragas.py
```

## 🚢 Production Checklist

- [ ] Configure production Gemini API key
- [ ] Set up external Chroma server or backup
- [ ] Configure logging and monitoring
- [ ] Set up database backups
- [ ] Configure CORS for production domain
- [ ] Set up SSL/TLS certificates
- [ ] Configure rate limiting
- [ ] Set up authentication/authorization

## 📈 Performance Tips

**Frontend:**
- Production build: `npm run build`
- Gzip compression in web server
- Asset caching with far-future expires

**Backend:**
- Connection pooling for Chroma
- Result caching with TTL
- Query timeout settings
- Load balancing for multiple workers

**Vector DB:**
- Regular backups of `chroma_db/`
- Monitor index size
- Optimize chunk size (default: 1024)

## 🎯 Quick Commands

```bash
# Start full stack
# Terminal 1
$env:PYTHONPATH="..."; python -m uvicorn src.main:app --reload --port 8000

# Terminal 2
cd frontend && npm run dev

# Ingest documents
python train.py

# Run tests
python test_rag.py

# RAGAS evaluation
python evaluate_ragas.py

# Production build
cd frontend && npm run build
```

## 🤝 Contributing

1. Create feature branch: `git checkout -b feature/your-feature`
2. Make changes and test: `python -m pytest tests/`
3. Run RAGAS evaluation for RAG changes
4. Submit PR with documentation

## 📄 License

[Your License Here]

## 📞 Support

For issues or questions:
1. Check [FULL_STACK_SETUP.md](FULL_STACK_SETUP.md) troubleshooting
2. Review logs in backend terminal
3. Check browser DevTools console
4. Review test output for error details

## 🎓 Architecture Decisions

See `docs/adr/` for detailed Architecture Decision Records on:
- Document chunking strategy
- Embedding model selection
- Vector DB choice (Chroma vs Pinecone)
- Confidence scoring mechanism
- Approval workflow design

## 📊 Success Metrics

- **Faithfulness**: ≥ 0.90 (RAGAS)
- **Response Time**: < 2 seconds
- **Uptime**: 99.9%
- **Document Coverage**: 15 chunks (expandable)
- **API Availability**: 100%

---

**Version**: 1.0.0  
**Last Updated**: June 5, 2026  
**Status**: Production Ready  
**Maintainers**: Compliance Team

**Ready to use! 🚀 Start with [FULL_STACK_SETUP.md](FULL_STACK_SETUP.md) or [frontend/QUICKSTART.md](frontend/QUICKSTART.md)**
