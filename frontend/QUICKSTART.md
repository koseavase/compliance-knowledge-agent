# React UI Quick Start Guide

Get the Compliance Knowledge Agent web interface running in 5 minutes.

## Prerequisites
- Node.js 16+ installed
- Backend running on http://localhost:8000
- Documents ingested into Chroma DB

## Quick Start

### Step 1: Install Dependencies
```bash
cd frontend
npm install
```

**Time:** ~1-2 minutes

### Step 2: Start Development Server
```bash
npm run dev
```

**Expected output:**
```
VITE v4.4.0  ready in 234 ms

➜  Local:   http://localhost:3000/
```

### Step 3: Open in Browser

Navigate to: **http://localhost:3000**

You should see the Compliance Knowledge Agent UI!

## What You Get

### 🔍 Query Tab
- Text input for compliance questions
- Jurisdiction selector
- Example questions
- Loading indicator

### 📊 Results Tab
- Answer with full text
- Confidence score visualization
- Approval status
- Citations and sources
- Retrieved documents list

### ✓ Approval Tab
- Review interface for pending responses
- Approval checklist
- Approve/Reject buttons
- Compliance verification

### 📋 Audit Log Tab
- Query history table
- Expandable details
- Statistics dashboard
- Approval tracking

## API Proxy

The dev server automatically proxies API requests:
- `http://localhost:3000/api/*` → `http://localhost:8000/api/*`

No additional configuration needed!

## Troubleshooting

### Port 3000 Already in Use
```bash
npm run dev -- --port 3001
```

### Cannot Connect to Backend
1. Verify backend is running: `curl http://localhost:8000/health`
2. Check proxy in `vite.config.js`
3. Try `http://localhost:8000/api/v1/query` directly

### Module Not Found
```bash
rm -rf node_modules package-lock.json
npm install
```

## Production Build

```bash
npm run build
npm run preview
```

Output in `dist/` directory ready for deployment.

## File Structure

```
frontend/
├── src/
│   ├── components/          # 5 React components
│   ├── styles/              # CSS styling
│   ├── App.jsx              # Main app
│   └── main.jsx             # Entry point
├── index.html               # HTML template
├── vite.config.js           # Vite config
├── package.json             # Dependencies
└── README.md                # Full docs
```

## Components

| Component | Purpose | Location |
|-----------|---------|----------|
| Header | Title & status | src/components/Header.jsx |
| QueryInterface | Question form | src/components/QueryInterface.jsx |
| ResultsDisplay | Answer & citations | src/components/ResultsDisplay.jsx |
| ApprovalGate | Review workflow | src/components/ApprovalGate.jsx |
| AuditLog | Query history | src/components/AuditLog.jsx |

## Styling

- Modern purple gradient theme
- Responsive design (mobile, tablet, desktop)
- Smooth animations
- Accessibility-friendly

## API Integration

Connected to these endpoints:
- `POST /api/v1/query` - Submit question
- `POST /api/v1/approval` - Approve/reject
- `GET /api/v1/audit` - Query history

## Tips

1. **Example Questions**: Click them to auto-populate
2. **Confidence Score**: 
   - ✅ Green (>80%) = Auto-approved
   - 🟡 Yellow (60-80%) = Manual review
   - 🔴 Red (<60%) = Needs approval
3. **Audit Log**: Expand rows for full details
4. **Mobile**: Fully responsive design

## Next Steps

1. Try example questions
2. Submit custom compliance query
3. Review results and citations
4. Test approval workflow
5. Check audit log for history

## Full Documentation

See `frontend/README.md` for:
- Advanced configuration
- Deployment options
- Docker setup
- Environment variables

---

**Ready to go!** 🚀

Open http://localhost:3000 and start using the Compliance Knowledge Agent.
