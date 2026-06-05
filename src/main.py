"""Main FastAPI application entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from src.core.config import settings
from src.core.logger import logger
from src.api import query, approval, audit


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app lifecycle."""
    logger.info("Starting Compliance Knowledge Agent...")
    yield
    logger.info("Shutting down...")

app = FastAPI(
    title="Compliance Knowledge Agent",
    description="RAG-based compliance query system for banking & financial services",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(query.router, prefix="/api/v1", tags=["Query"])
app.include_router(approval.router, prefix="/api/v1", tags=["Approval"])
app.include_router(audit.router, prefix="/api/v1", tags=["Audit"])

@app.get("/health")
async def health():
    """Health check endpoint."""
    return {"status": "healthy", "service": "compliance-agent"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
