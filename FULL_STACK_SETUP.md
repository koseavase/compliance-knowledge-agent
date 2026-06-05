# Compliance Knowledge Agent - Full Stack Setup

Complete setup guide for running both backend (FastAPI) and frontend (React) together.

## Architecture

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

## Prerequisites

- Python 3.10+
- Node.js 16+
- npm or yarn

## Backend Setup

### 1. Install Python Dependencies

```bash
cd c:\Users\1000024511\Desktop\compliance-knowledge-agent
pip install -r requirements.txt
```

### 2. Configure Environment

The `.env` file is already configured with:
- Gemini API key
- Chroma vector DB settings
- Trust architecture thresholds

### 3. Ingest Documents

```bash
python train.py
```

This will:
- Initialize Chroma vector database
- Load policy documents from `data/sample_policies/`
- Create embeddings for 15 document chunks
- Display training summary

### 4. Start Backend Server

```bash
$env:PYTHONPATH="C:\Users\1000024511\Desktop\compliance-knowledge-agent"
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Or simply:

```bash
python src/main.py
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
✓ Using Chroma vector database
Application startup complete.
```

## Frontend Setup

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Backend URL

Edit `frontend/vite.config.js` if backend runs on different host/port:

```javascript
proxy: {
  '/api': {
    target: 'http://localhost:8000',  // Change here
    changeOrigin: true
  }
}
```

### 3. Start Development Server

```bash
npm run dev
```

**Expected output:**
```
VITE v4.4.0  ready in 234 ms

➜  Local:   http://localhost:3000/
```

## Usage

### 1. Open Browser

Navigate to: **http://localhost:3000**

### 2. Submit a Query

1. Click "🔍 Query" tab
2. Optionally select jurisdiction (US, EU, UK, APAC)
3. Enter your compliance question
4. Click "Search Knowledge Base" button

Example questions:
- "What is the maximum wire transfer amount without approval?"
- "What are the data retention policies for customer records?"
- "How should suspicious activity be reported?"

### 3. Review Results

1. Answer tab shows:
   - Compliance answer
   - Confidence score (0-100%)
   - Approval status
   - Source citations
   - Retrieved documents

### 4. Approve Response (if needed)

If confidence < 80%:
1. Click "✓ Approval" tab
2. Review answer and sources
3. Check compliance checklist
4. Click "Approve" or "Reject"

### 5. Check Audit Log

1. Click "📋 Audit Log" tab
2. View all queries and decisions
3. Click "▶ Details" to expand
4. See statistics at bottom

## Testing

### Backend Test

```bash
python test_rag.py
```

**Expected output:**
```
COMPLIANCE KNOWLEDGE AGENT - RAG PIPELINE TEST

✓ Health Check - PASS
✓ Query API - PASS

Overall: ✓ ALL TESTS PASSED
```

### Frontend Test (Manual)

1. Open browser DevTools (F12)
2. Check Console tab for errors
3. Try example queries
4. Verify approval workflow

## Deployment

### Development Environment

**Terminal 1 - Backend:**
```bash
cd c:\Users\1000024511\Desktop\compliance-knowledge-agent
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Production Build

**Backend:**
```bash
# Use gunicorn for production
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 src.main:app
```

**Frontend:**
```bash
cd frontend
npm run build

# Serve with any static server
npm run preview  # Or use nginx, apache, etc.
```

## Troubleshooting

### Issue: CORS Errors in Console

**Solution:**
- Ensure backend is running on port 8000
- Check proxy config in vite.config.js
- Verify CORS is enabled in FastAPI

### Issue: Backend Port Already in Use

**Solution:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID with actual number)
taskkill /PID <PID> /F

# Or use different port
python -m uvicorn src.main:app --port 8001
```

### Issue: Frontend API Connection Refused

**Solution:**
1. Verify backend is running: `curl http://localhost:8000/health`
2. Check proxy settings in vite.config.js
3. Try accessing backend directly: `http://localhost:8000/api/v1/query`

### Issue: Chroma Database Errors

**Solution:**
```bash
# Reingest documents
python train.py

# Check vector DB directory
ls -la ./chroma_db/
```

### Issue: No Documents Retrieved

**Solution:**
1. Run `python train.py` to populate vector DB
2. Check vector DB has documents: 15 chunks expected
3. Verify embeddings were created

## File Structure

```
compliance-knowledge-agent/
├── frontend/                    # React UI
│   ├── src/
│   │   ├── components/         # React components
│   │   ├── styles/             # CSS files
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── vite.config.js
│   ├── package.json
│   └── README.md
│
├── src/                         # Python Backend
│   ├── api/                    # API endpoints
│   ├── core/                   # Config, logging
│   ├── domain/                 # Business logic
│   ├── infrastructure/         # DB, API clients
│   ├── rag/                    # RAG pipeline
│   ├── evaluation/             # RAGAS evaluation
│   └── main.py                 # FastAPI app
│
├── data/                       # Data directory
│   ├── sample_policies/        # Policy documents
│   └── evaluation/             # RAGAS golden set
│
├── chroma_db/                  # Chroma vector store (auto-created)
├── .env                        # Configuration
├── requirements.txt            # Python dependencies
├── train.py                    # Document ingestion
├── evaluate_ragas.py           # RAGAS evaluation
└── README.md                   # Project docs
```

## API Endpoints

### Health Check
```bash
GET /health
```

### Query Compliance
```bash
POST /api/v1/query
Content-Type: application/json

{
  "question": "What is the maximum wire transfer?",
  "jurisdiction": "US",
  "context_type": "policy"
}

Response:
{
  "query_id": "uuid",
  "answer": "...",
  "confidence_score": 0.85,
  "approval_status": "approved",
  "citations": [...],
  "source_documents": [...]
}
```

### Submit Approval
```bash
POST /api/v1/approval
Content-Type: application/json

{
  "query_id": "uuid",
  "approved": true,
  "reviewed_by": "admin"
}
```

### Get Audit Log
```bash
GET /api/v1/audit
```

## Performance Tips

### Frontend
- Use production build for faster load times
- Enable gzip compression in web server
- Cache static assets (JS, CSS)
- Consider CDN for assets

### Backend
- Use connection pooling for vector DB
- Implement result caching
- Monitor Chroma performance
- Scale with multiple workers

### Vector DB
- Regular backups of chroma_db/
- Monitor index size
- Optimize chunk size
- Consider external Chroma server for production

## Next Steps

1. ✅ Backend running with Chroma
2. ✅ Frontend UI complete
3. 🔄 Add authentication/authorization
4. 🔄 Integrate external Chroma server
5. 🔄 Add more policy documents
6. 🔄 Enhance RAGAS evaluation metrics
7. 🔄 Set up CI/CD pipeline

## Support

For issues or questions:
1. Check troubleshooting section above
2. Review logs in both backend and frontend
3. Check browser DevTools console
4. Review FastAPI logs

---

**Full Stack Version**: 1.0.0  
**Last Updated**: June 4, 2026  
**Status**: Production Ready
