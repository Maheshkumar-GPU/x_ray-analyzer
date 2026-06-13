"""
Centralized configuration for the MedVision AI backend.

All file paths, constants, and tunable parameters live here so that
other modules never hardcode paths/values directly.
"""

import os
from pathlib import Path

# ---------------------------------------------------------------------------
# Base paths
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent          # backend/
STORAGE_DIR = BASE_DIR / "storage"
UPLOAD_DIR = STORAGE_DIR / "uploads"
ENHANCED_DIR = STORAGE_DIR / "enhanced"
REPORTS_DIR = BASE_DIR.parent / "reports"                   # medvision-ai/reports

for d in (UPLOAD_DIR, ENHANCED_DIR, REPORTS_DIR):
    d.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
MODEL_PATH = BASE_DIR / "app" / "services" / "mobilenetv2_xray.h5"
MODEL_INPUT_SIZE = (224, 224)          # MobileNetV2 expected input size
CLASS_NAMES = ["Normal", "Possible Abnormality"]

# ---------------------------------------------------------------------------
# Image enhancement pipeline parameters
# ---------------------------------------------------------------------------
RESIZE_DIM = (512, 512)                # (width, height) for processing
NLM_H = 10                             # Non-Local Means filter strength
NLM_TEMPLATE_WINDOW_SIZE = 7
NLM_SEARCH_WINDOW_SIZE = 21

CLAHE_CLIP_LIMIT = 2.0
CLAHE_TILE_GRID_SIZE = (8, 8)

UNSHARP_KERNEL_SIZE = (5, 5)
UNSHARP_SIGMA = 1.0
UNSHARP_AMOUNT = 1.5                   # sharpening strength
UNSHARP_THRESHOLD = 0

# ---------------------------------------------------------------------------
# Upload limits
# ---------------------------------------------------------------------------
MAX_FILES_PER_REQUEST = 20
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"}
MAX_FILE_SIZE_MB = 15

# ---------------------------------------------------------------------------
# CORS
# ---------------------------------------------------------------------------
ALLOWED_ORIGINS = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5173,http://localhost:3000"
).split(",")

# ---------------------------------------------------------------------------
# Disclaimer text (shared across AI Assistant + PDF report)
# ---------------------------------------------------------------------------
DISCLAIMER_TEXT = (
    "This tool is for screening assistance only and is not a medical "
    "diagnosis system."
)
