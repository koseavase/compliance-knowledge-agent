from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_heading(doc, text, level):
    """Add a heading to the document"""
    return doc.add_heading(text, level=level)

def add_subheading(doc, text):
    """Add a subheading"""
    return doc.add_heading(text, level=2)

def add_section_heading(doc, text):
    """Add a section heading"""
    return doc.add_heading(text, level=3)

def shade_paragraph(paragraph, color):
    """Add background color to paragraph"""
    shading_elm = OxmlElement('w:shd')
    shading_elm.set(qn('w:fill'), color)
    paragraph._element.get_or_add_pPr().append(shading_elm)

def create_design_document():
    """Create the high-level design document"""
    doc = Document()
    
    # Title
    title = doc.add_heading('Compliance Knowledge Agent', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('High-Level Design & End-to-End Flow')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_format = subtitle.runs[0].font
    subtitle_format.size = Pt(14)
    subtitle_format.italic = True
    
    # Executive Summary
    add_heading(doc, '1. Executive Summary', 1)
    doc.add_paragraph(
        'The Compliance Knowledge Agent is an intelligent Banking & Financial Services RAG '
        '(Retrieval-Augmented Generation) system designed to help compliance officers quickly '
        'access policy information with high faithfulness and regulatory safety. The system '
        'combines advanced NLP, vector databases, and human-in-the-loop approval gates to ensure '
        'accurate, cited, and trustworthy compliance responses.'
    )
    
    # System Overview
    add_heading(doc, '2. System Architecture Overview', 1)
    doc.add_paragraph(
        'The Compliance Knowledge Agent is built on a modern, scalable architecture with three '
        'primary layers:'
    )
    
    # Architecture layers
    add_section_heading(doc, '2.1 Presentation Layer (Frontend)')
    ul = doc.add_paragraph('React 18.2 web application running on Port 3000', style='List Bullet')
    doc.add_paragraph('Vite 4.5 build tool for fast development and production builds', style='List Bullet')
    doc.add_paragraph('Five key components: Header, Query Interface, Results Display, Approval Gate, Audit Log', style='List Bullet')
    doc.add_paragraph('Modern CSS with responsive design and real-time user feedback', style='List Bullet')
    
    add_section_heading(doc, '2.2 API Layer (Backend)')
    doc.add_paragraph('FastAPI framework running on Port 8000', style='List Bullet')
    doc.add_paragraph('Three primary API modules: Query, Approval, and Audit', style='List Bullet')
    doc.add_paragraph('RESTful endpoints for query submission, approval workflow, and audit log retrieval', style='List Bullet')
    doc.add_paragraph('Structured logging and error handling', style='List Bullet')
    
    add_section_heading(doc, '2.3 Data & AI Layer')
    doc.add_paragraph('Chroma vector database for local, persistent document storage', style='List Bullet')
    doc.add_paragraph('Google Gemini LLM for natural language generation', style='List Bullet')
    doc.add_paragraph('Sentence-Transformers for document embeddings (384-dimensional)', style='List Bullet')
    doc.add_paragraph('LangChain framework for RAG pipeline orchestration', style='List Bullet')
    
    # Domain-Driven Design
    add_heading(doc, '3. Domain-Driven Design (DDD)', 1)
    doc.add_paragraph(
        'The system is organized into three bounded contexts aligned with business domains:'
    )
    
    add_section_heading(doc, '3.1 Policy Context')
    doc.add_paragraph(
        'Manages internal policy documents, versioning, and approval workflows. '
        'Contains domain models for policy documents, metadata, and compliance mappings.',
        style='List Bullet'
    )
    
    add_section_heading(doc, '3.2 Regulation Context')
    doc.add_paragraph(
        'Handles regulatory bulletins, jurisdiction tracking, and compliance mappings. '
        'Maintains relationships between policies and regulatory requirements.',
        style='List Bullet'
    )
    
    add_section_heading(doc, '3.3 Audit Context')
    doc.add_paragraph(
        'Tracks audit findings, risk assessments, and remediation efforts. '
        'Maintains complete audit trails of all queries, approvals, and decisions.',
        style='List Bullet'
    )
    
    # RAG Pipeline
    add_heading(doc, '4. RAG Pipeline', 1)
    doc.add_paragraph(
        'The Retrieval-Augmented Generation pipeline combines document retrieval with '
        'language model generation to produce accurate, cited responses:'
    )
    
    add_section_heading(doc, '4.1 Document Ingestion')
    doc.add_paragraph(
        'Load policy documents (currently 3 documents, 15 chunks)',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Chunk documents into semantic units (default: 1024 tokens per chunk)',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Generate embeddings using Sentence-Transformers (all-MiniLM-L6-v2)',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Store embeddings and chunks in Chroma vector database',
        style='List Bullet'
    )
    
    add_section_heading(doc, '4.2 Query Processing')
    doc.add_paragraph(
        'User submits compliance question through the frontend',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Backend converts query to embedding using same model',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Semantic similarity search retrieves top-K relevant chunks',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Retrieved chunks optionally reranked for relevance',
        style='List Bullet'
    )
    
    add_section_heading(doc, '4.3 Response Generation')
    doc.add_paragraph(
        'Combine retrieved chunks with user query as context',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Prompt Gemini LLM to generate answer grounded in context',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Calculate confidence score (0-100) based on relevance and context quality',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Include citations linking answer to source documents',
        style='List Bullet'
    )
    
    # End-to-End Flow
    add_heading(doc, '5. End-to-End User Flow', 1)
    
    # Create a table for the flow
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Light Grid Accent 1'
    
    # Header row
    header_cells = table.rows[0].cells
    header_cells[0].text = 'Step'
    header_cells[1].text = 'Component'
    header_cells[2].text = 'Action'
    
    # Flow steps
    steps = [
        ('1', 'Frontend (React)', 'User enters compliance question and submits query'),
        ('2', 'Query API', 'Receives query, passes to RAG pipeline'),
        ('3', 'Embeddings Service', 'Converts query to vector embedding'),
        ('4', 'Chroma Vector DB', 'Performs similarity search, retrieves top chunks'),
        ('5', 'Gemini LLM', 'Generates answer grounded in retrieved context'),
        ('6', 'Approval System', 'Evaluates confidence score against thresholds'),
        ('7', 'Audit System', 'Logs query, response, and approval decision'),
    ]
    
    for step, component, action in steps:
        row = table.add_row()
        row_cells = row.cells
        row_cells[0].text = step
        row_cells[1].text = component
        row_cells[2].text = action
    
    # Trust Architecture
    add_heading(doc, '6. Trust Architecture & Approval Workflow', 1)
    
    doc.add_paragraph(
        'The system implements a confidence-based approval workflow to ensure regulatory compliance:'
    )
    
    add_section_heading(doc, '6.1 Confidence Thresholds')
    doc.add_paragraph(
        'Confidence ≥ 80%: Auto-approved (low risk)',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Confidence 60-80%: Pending manual review (medium risk)',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Confidence < 60%: Requires approval (high risk)',
        style='List Bullet'
    )
    
    add_section_heading(doc, '6.2 Approval Workflow')
    table2 = doc.add_table(rows=1, cols=2)
    table2.style = 'Light Grid Accent 1'
    
    header_cells = table2.rows[0].cells
    header_cells[0].text = 'Stage'
    header_cells[1].text = 'Description'
    
    workflow_steps = [
        ('Generation', 'System generates response with confidence score and citations'),
        ('Routing', 'Response routed to auto-approve or approval queue based on confidence'),
        ('Review', 'Compliance officer reviews answer, sources, and context'),
        ('Decision', 'Officer approves or rejects with reasoning'),
        ('Logging', 'Decision logged to audit trail with timestamp and reviewer'),
    ]
    
    for stage, desc in workflow_steps:
        row = table2.add_row()
        row_cells = row.cells
        row_cells[0].text = stage
        row_cells[1].text = desc
    
    # Technology Stack
    add_heading(doc, '7. Technology Stack', 1)
    
    add_section_heading(doc, '7.1 Backend')
    doc.add_paragraph('FastAPI - Modern Python web framework', style='List Bullet')
    doc.add_paragraph('LangChain - RAG framework and LLM orchestration', style='List Bullet')
    doc.add_paragraph('Chroma - Local vector database', style='List Bullet')
    doc.add_paragraph('Google Gemini API - Large language model', style='List Bullet')
    doc.add_paragraph('Sentence-Transformers - Embedding model (all-MiniLM-L6-v2)', style='List Bullet')
    
    add_section_heading(doc, '7.2 Frontend')
    doc.add_paragraph('React 18.2 - UI library', style='List Bullet')
    doc.add_paragraph('Vite 4.5 - Build tool and dev server', style='List Bullet')
    doc.add_paragraph('CSS3 - Responsive styling with animations', style='List Bullet')
    
    add_section_heading(doc, '7.3 Infrastructure')
    doc.add_paragraph('Python 3.10+ - Backend runtime', style='List Bullet')
    doc.add_paragraph('Node.js 16+ - Frontend runtime', style='List Bullet')
    doc.add_paragraph('Docker - Containerization', style='List Bullet')
    
    # Key Features
    add_heading(doc, '8. Key Features & Capabilities', 1)
    
    add_section_heading(doc, '8.1 High-Fidelity Responses')
    doc.add_paragraph('Confidence scoring (0-100%)', style='List Bullet')
    doc.add_paragraph('Citation tracking with source documents', style='List Bullet')
    doc.add_paragraph('Retrieved document context provided to user', style='List Bullet')
    doc.add_paragraph('RAGAS evaluation framework (target: ≥0.90 faithfulness)', style='List Bullet')
    
    add_section_heading(doc, '8.2 Human-in-the-Loop Approval')
    doc.add_paragraph('Automatic approval for high-confidence responses (≥80%)', style='List Bullet')
    doc.add_paragraph('Manual review workflow for uncertain answers', style='List Bullet')
    doc.add_paragraph('Approval checklist for compliance verification', style='List Bullet')
    doc.add_paragraph('One-click approve/reject decision making', style='List Bullet')
    
    add_section_heading(doc, '8.3 Complete Audit Trail')
    doc.add_paragraph('Query history with timestamps', style='List Bullet')
    doc.add_paragraph('Approval decisions and reviewer information', style='List Bullet')
    doc.add_paragraph('Statistics dashboard', style='List Bullet')
    doc.add_paragraph('Searchable and expandable audit records', style='List Bullet')
    
    # Evaluation Metrics
    add_heading(doc, '9. Quality Metrics & Evaluation', 1)
    
    doc.add_paragraph(
        'The system uses the RAGAS (RAG Assessment) framework to measure response quality '
        'against a golden set of 10 Q&A pairs:'
    )
    
    table3 = doc.add_table(rows=1, cols=4)
    table3.style = 'Light Grid Accent 1'
    
    header_cells = table3.rows[0].cells
    header_cells[0].text = 'Metric'
    header_cells[1].text = 'Target'
    header_cells[2].text = 'Purpose'
    header_cells[3].text = 'Status'
    
    metrics = [
        ('Faithfulness', '≥ 0.90', 'Answers grounded in retrieved documents', 'Baseline'),
        ('Answer Relevancy', '≥ 0.85', 'Answers directly address questions', 'Baseline'),
        ('Context Recall', '≥ 0.80', 'All relevant documents retrieved', 'Baseline'),
        ('Context Precision', '≥ 0.75', 'Retrieved documents are relevant', 'Baseline'),
    ]
    
    for metric, target, purpose, status in metrics:
        row = table3.add_row()
        row_cells = row.cells
        row_cells[0].text = metric
        row_cells[1].text = target
        row_cells[2].text = purpose
        row_cells[3].text = status
    
    # Failure Modes & Mitigation
    add_heading(doc, '10. Failure Modes & Mitigation Strategies', 1)
    
    doc.add_paragraph(
        'The system implements graceful degradation with multiple fallback levels:'
    )
    
    failure_modes = [
        ('Vector DB Unavailable', 'Fallback to Pinecone → Use mock database'),
        ('LLM API Errors', 'Cached responses → Graceful error messages'),
        ('Malformed Documents', 'Validation in chunking → Skip invalid chunks'),
        ('High Latency Queries', 'Result caching → Timeout handling'),
        ('Citation Errors', 'Confidence reduction → Manual review required'),
    ]
    
    for mode, mitigation in failure_modes:
        p = doc.add_paragraph(f'{mode}: ', style='List Bullet')
        p.add_run(mitigation).italic = True
    
    # Deployment Options
    add_heading(doc, '11. Deployment Options', 1)
    
    add_section_heading(doc, '11.1 Development Mode')
    doc.add_paragraph(
        'Backend: FastAPI with auto-reload on file changes',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Frontend: Vite dev server with hot module replacement',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Vector DB: Local Chroma database',
        style='List Bullet'
    )
    
    add_section_heading(doc, '11.2 Docker Deployment')
    doc.add_paragraph(
        'docker-compose.yml for multi-container orchestration',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Dockerfile for containerized backend',
        style='List Bullet'
    )
    
    add_section_heading(doc, '11.3 Production Build')
    doc.add_paragraph(
        'Frontend: npm run build → optimized static assets',
        style='List Bullet'
    )
    doc.add_paragraph(
        'Backend: Gunicorn with multiple workers for load balancing',
        style='List Bullet'
    )
    
    # Configuration
    add_heading(doc, '12. Configuration & Environment', 1)
    
    doc.add_paragraph(
        'Environment variables (.env file):'
    )
    
    doc.add_paragraph('GEMINI_API_KEY - Google Gemini API key', style='List Bullet')
    doc.add_paragraph('VECTOR_DB_TYPE - chroma | pinecone | mock', style='List Bullet')
    doc.add_paragraph('CONFIDENCE_AUTO_APPROVE_THRESHOLD - Default: 0.80', style='List Bullet')
    doc.add_paragraph('CONFIDENCE_PENDING_THRESHOLD - Default: 0.60', style='List Bullet')
    doc.add_paragraph('LOG_LEVEL - INFO | DEBUG | WARNING', style='List Bullet')
    
    # Data Flow Diagram Description
    add_heading(doc, '13. Complete Data Flow', 1)
    
    flow_text = (
        'Query Submission → Embedding Generation → Vector Search → Chunk Retrieval → '
        'Reranking → Context Assembly → LLM Generation → Confidence Calculation → '
        'Approval Routing → Manual Review (if needed) → Audit Logging → User Response'
    )
    
    doc.add_paragraph(flow_text)
    
    # Document Ingestion Summary
    add_heading(doc, '14. Current System Status', 1)
    
    doc.add_paragraph('Documents Ingested: 3 policy documents', style='List Bullet')
    doc.add_paragraph('Total Chunks: 15 semantic chunks', style='List Bullet')
    doc.add_paragraph('Embedding Model: all-MiniLM-L6-v2 (384-dimensional)', style='List Bullet')
    doc.add_paragraph('Golden Evaluation Set: 10 Q&A pairs', style='List Bullet')
    doc.add_paragraph('Vector Database: Chroma (local, persistent)', style='List Bullet')
    doc.add_paragraph('Average Expected Confidence: 91.10%', style='List Bullet')
    
    # Success Metrics
    add_heading(doc, '15. Success Metrics', 1)
    
    doc.add_paragraph('Faithfulness: ≥ 0.90 (RAGAS)', style='List Bullet')
    doc.add_paragraph('Response Time: < 2 seconds', style='List Bullet')
    doc.add_paragraph('Uptime: 99.9%', style='List Bullet')
    doc.add_paragraph('Document Coverage: 15+ chunks (expandable)', style='List Bullet')
    doc.add_paragraph('API Availability: 100%', style='List Bullet')
    doc.add_paragraph('User Satisfaction: High (via audit trail)', style='List Bullet')
    
    # Conclusion
    add_heading(doc, '16. Conclusion', 1)
    doc.add_paragraph(
        'The Compliance Knowledge Agent combines modern AI/ML technologies with '
        'rigorous compliance practices to provide compliance officers with a trustworthy, '
        'auditable system for accessing policy information. The architecture is designed '
        'for scalability, reliability, and regulatory compliance with human oversight at '
        'critical decision points.'
    )
    
    # Save the document
    doc.save('Compliance_Knowledge_Agent_Design_Doc.docx')
    print('✓ Document created: Compliance_Knowledge_Agent_Design_Doc.docx')

if __name__ == '__main__':
    create_design_document()
