"""
Report Route
--------------
GET /api/report/{image_id}

Generates (and returns) a PDF report for a previously-processed image,
containing the original image, enhanced image, quality metrics,
classification result, and timestamp.
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

from app.config import UPLOAD_DIR, ENHANCED_DIR
from app.services import storage
from app.services.pdf_report import generate_report

router = APIRouter(prefix="/api/report", tags=["Report"])


@router.get("/{image_id}")
async def download_report(image_id: str):
    """Generate and download a PDF report for the given image id."""
    record = storage.get_record(image_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Image record not found.")

    original_path = UPLOAD_DIR / record["original_image_path"]
    enhanced_path = ENHANCED_DIR / record["enhanced_image_path"]

    if not original_path.exists() or not enhanced_path.exists():
        raise HTTPException(status_code=404, detail="Image files not found on server.")

    pdf_path = generate_report(record, original_path, enhanced_path)

    return FileResponse(
        path=str(pdf_path),
        media_type="application/pdf",
        filename=f"MedVisionAI_Report_{image_id}.pdf",
    )
