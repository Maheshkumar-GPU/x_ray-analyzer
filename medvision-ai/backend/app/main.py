"""
MedVision AI - FastAPI Application Entrypoint
================================================

Run locally with:
    uvicorn app.main:app --reload --port 8000

API docs:
    http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import ALLOWED_ORIGINS, UPLOAD_DIR, ENHANCED_DIR
from app.routes import enhance, classify, report, dashboard

app = FastAPI(
    title="MedVision AI API",
    description=(
        "Backend API for MedVision AI - Portable X-ray Enhancement and "
        "Screening System. Provides image enhancement, quality metrics, "
        "AI screening, AI assistant explanations, dashboard statistics, "
        "and PDF report generation."
    ),
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# CORS - allow frontend (Vercel / local dev) to call this API
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Static file mounts - serve original/enhanced images
# ---------------------------------------------------------------------------
app.mount("/api/images/original", StaticFiles(directory=str(UPLOAD_DIR)), name="original-images")
app.mount("/api/images/enhanced", StaticFiles(directory=str(ENHANCED_DIR)), name="enhanced-images")

# ---------------------------------------------------------------------------
# Routers
# ---------------------------------------------------------------------------
app.include_router(enhance.router)
app.include_router(classify.router)
app.include_router(report.router)
app.include_router(dashboard.router)


@app.get("/", tags=["Health"])
async def root():
    """Simple health-check / welcome endpoint."""
    return {
        "status": "ok",
        "service": "MedVision AI API",
        "docs": "/docs",
    }


@app.get("/api/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}
