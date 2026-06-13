"""
Storage Service
-----------------
Handles:
  - Saving original / enhanced images to disk
  - Maintaining an in-memory record store of processed images
    (used by the Dashboard and Report routes)

NOTE: For a hackathon-scale project an in-memory store is sufficient and
keeps the deployment simple (no external DB required). For production use,
swap `RECORDS` for a real database (e.g. PostgreSQL / SQLite).
"""

import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional

import cv2
import numpy as np

from app.config import UPLOAD_DIR, ENHANCED_DIR

# In-memory store: { image_id: record_dict }
RECORDS: Dict[str, dict] = {}


def generate_image_id() -> str:
    return uuid.uuid4().hex[:12]


def save_image(image: np.ndarray, directory: Path, image_id: str, suffix: str) -> str:
    """Save a numpy image array to disk as PNG and return the filename."""
    filename = f"{image_id}_{suffix}.png"
    path = directory / filename
    cv2.imwrite(str(path), image)
    return filename


def save_original(image: np.ndarray, image_id: str) -> str:
    return save_image(image, UPLOAD_DIR, image_id, "original")


def save_enhanced(image: np.ndarray, image_id: str) -> str:
    return save_image(image, ENHANCED_DIR, image_id, "enhanced")


def create_record(
    image_id: str,
    original_filename: str,
    original_path: str,
    enhanced_path: str,
    metrics: dict,
    classification: dict,
) -> dict:
    """Create and store a processed-image record."""
    record = {
        "id": image_id,
        "original_filename": original_filename,
        "original_image_path": original_path,
        "enhanced_image_path": enhanced_path,
        "metrics": metrics,
        "classification": classification,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    RECORDS[image_id] = record
    return record


def get_record(image_id: str) -> Optional[dict]:
    return RECORDS.get(image_id)


def list_records() -> List[dict]:
    return list(RECORDS.values())


def get_dashboard_stats() -> dict:
    """Aggregate statistics across all processed images."""
    records = list_records()
    total = len(records)

    if total == 0:
        return {
            "total_images_processed": 0,
            "average_processing_time_ms": 0.0,
            "normal_count": 0,
            "abnormal_count": 0,
            "average_confidence": 0.0,
        }

    total_time = sum(r["metrics"]["processing_time_ms"] for r in records)
    total_conf = sum(r["classification"]["confidence"] for r in records)
    normal_count = sum(1 for r in records if r["classification"]["label"] == "Normal")
    abnormal_count = total - normal_count

    return {
        "total_images_processed": total,
        "average_processing_time_ms": round(total_time / total, 2),
        "normal_count": normal_count,
        "abnormal_count": abnormal_count,
        "average_confidence": round(total_conf / total, 4),
    }
