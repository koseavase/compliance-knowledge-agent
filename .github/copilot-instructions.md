# Compliance Knowledge Agent - Project Instructions

## Project Overview
Banking & Financial Services RAG system for compliance officers to query policy corpus with high faithfulness and regulatory safety.

## Architecture
- **Backend**: Python FastAPI
- **ML Stack**: RAG pipeline, Gemini API, HuggingFace embeddings, vector DB
- **Design**: DDD bounded contexts (Policy/Audit/Regulation)
- **Trust**: Human-in-the-loop approval gates
- **Evaluation**: RAGAS framework (target: faithfulness ≥0.90)

## Setup Steps
1. Install Python 3.10+, FastAPI, LangChain, RAGAS
2. Configure Gemini API key in .env
3. Setup vector DB (Pinecone/Weaviate)
4. Load synthetic policy documents
5. Build and test RAG pipeline
6. Run RAGAS evaluation on golden set
7. Launch FastAPI server

## Key Deliverables
- Working RAG pipeline with citation tracking
- ADR documentation for technical choices
- Trust Boundary Canvas
- Failure Mode Register (8+ rows)
- RAGAS scorecard (10 golden Q&A pairs)

## Development Commands
- `pip install -r requirements.txt` - Install dependencies
- `python -m pytest tests/` - Run tests
- `python src/main.py` - Start FastAPI server
- `python src/evaluation/ragas_eval.py` - Run RAGAS evaluation
