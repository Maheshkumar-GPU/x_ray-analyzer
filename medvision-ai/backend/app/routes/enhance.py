"""
Enhance Route
---------------
POST /api/enhance

Accepts up to 20 X-ray images, runs each through:
  1. Enhancement pipeline (resize, grayscale, denoise, CLAHE, unsharp mask)
  2. Quality metrics (SSIM, PSNR, processing time)
  3. AI classification (MobileNetV2 / mock fallback)
  4. Persists original + enhanced images and a record for the dashboard.

Returns a list of results, one per image.
"""

import time
import logging

import cv2
import numpy as np
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse

from app.config import MAX_FILES_PER_REQUEST, ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB
from app.models.schemas import BatchProcessResponse
from app.services.enhancement import enhance_image
from app.services.metrics import compute_metrics
from app.services.classifier import classify_image
from app.services import storage

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["Enhancement"])


def _validate_file(upload: UploadFile, contents: bytes):
    ext = "." + upload.filename.rsplit(".", 1)[-1].lower() if "." in upload.filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type '{ext}' for '{upload.filename}'. "
                   f"Allowed: {sorted(ALLOWED_EXTENSIONS)}",
        )
    size_mb = len(contents) / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(
            status_code=400,
            detail=f"File '{upload.filename}' is {size_mb:.2f} MB, "
                   f"exceeding the {MAX_FILE_SIZE_MB} MB limit.",
        )


@router.post("/enhance", response_model=BatchProcessResponse)
async def enhance_images(files: list[UploadFile] = File(...)):
    """Process up to 20 uploaded X-ray images end-to-end."""
    if len(files) == 0:
        raise HTTPException(status_code=400, detail="No files uploaded.")

    if len(files) > MAX_FILES_PER_REQUEST:
        raise HTTPException(
            status_code=400,
            detail=f"Too many files. Max {MAX_FILES_PER_REQUEST} allowed per request.",
        )

    results = []

    for upload in files:
        contents = await upload.read()
        _validate_file(upload, contents)

        # Decode image bytes -> numpy array
        np_arr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        if image is None:
            raise HTTPException(
                status_code=400,
                detail=f"Could not decode image '{upload.filename}'. "
                       f"File may be corrupted or in an unsupported format.",
            )

        start_time = time.perf_counter()

        # --- Enhancement pipeline ---
        pipeline_output = enhance_image(image)
        original_resized = pipeline_output["original_resized"]
        enhanced = pipeline_output["enhanced"]

        # --- Classification (runs on enhanced image) ---
        classification = classify_image(enhanced)

        elapsed_ms = (time.perf_counter() - start_time) * 1000.0

        # --- Metrics ---
        metrics = compute_metrics(original_resized, enhanced, elapsed_ms)

        # --- Persist images ---
        image_id = storage.generate_image_id()
        original_filename = storage.save_original(original_resized, image_id)
        enhanced_filename = storage.save_enhanced(enhanced, image_id)

        record = storage.create_record(
            image_id=image_id,
            original_filename=upload.filename,
            original_path=original_filename,
            enhanced_path=enhanced_filename,
            metrics=metrics,
            classification=classification,
        )

        results.append(
            {
                "id": image_id,
                "original_filename": upload.filename,
                "original_image_url": f"/api/images/original/{original_filename}",
                "enhanced_image_url": f"/api/images/enhanced/{enhanced_filename}",
                "metrics": metrics,
                "classification": classification,
                "timestamp": record["timestamp"],
            }
        )

    return JSONResponse(content={"results": results})
