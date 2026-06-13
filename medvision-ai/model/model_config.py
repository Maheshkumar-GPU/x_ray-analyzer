"""
Model Configuration
---------------------
Shared constants for dataset preparation, training, and inference of the
MobileNetV2-based chest X-ray screening model.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
MODEL_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = MODEL_DIR.parent

DATASET_DIR = PROJECT_ROOT / "dataset"
IMAGES_DIR = DATASET_DIR / "images"
LABELS_CSV = DATASET_DIR / "labels.csv"

OUTPUT_DIR = MODEL_DIR / "output"
MODEL_OUTPUT_PATH = OUTPUT_DIR / "mobilenetv2_xray.h5"

# Backend location to copy the trained model to for the API to use
BACKEND_MODEL_PATH = PROJECT_ROOT / "backend" / "app" / "services" / "mobilenetv2_xray.h5"

# ---------------------------------------------------------------------------
# Image / model parameters
# ---------------------------------------------------------------------------
IMG_SIZE = (224, 224)        # MobileNetV2 default input size
BATCH_SIZE = 16
EPOCHS = 10
LEARNING_RATE = 1e-4
VALIDATION_SPLIT = 0.2

CLASS_NAMES = ["Normal", "Possible Abnormality"]

# NIH Chest X-ray "No Finding" label maps to "Normal" (0).
# Any other finding label maps to "Possible Abnormality" (1).
NORMAL_LABEL = "No Finding"
