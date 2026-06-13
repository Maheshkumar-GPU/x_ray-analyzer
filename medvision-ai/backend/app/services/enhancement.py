"""
Image Enhancement Pipeline
---------------------------
Implements the full enhancement pipeline requested for MedVision AI:

1. Resize image
2. Grayscale conversion
3. Non-Local Means Denoising
4. CLAHE Contrast Enhancement
5. Unsharp Masking
6. Return / save enhanced image

All steps use OpenCV + NumPy and are exposed as small, testable functions
plus a single `enhance_image` orchestrator.
"""

import cv2
import numpy as np

from app.config import (
    RESIZE_DIM,
    NLM_H,
    NLM_TEMPLATE_WINDOW_SIZE,
    NLM_SEARCH_WINDOW_SIZE,
    CLAHE_CLIP_LIMIT,
    CLAHE_TILE_GRID_SIZE,
    UNSHARP_KERNEL_SIZE,
    UNSHARP_SIGMA,
    UNSHARP_AMOUNT,
    UNSHARP_THRESHOLD,
)


def resize_image(image: np.ndarray, dim: tuple = RESIZE_DIM) -> np.ndarray:
    """Resize image to a fixed processing resolution."""
    return cv2.resize(image, dim, interpolation=cv2.INTER_AREA)


def to_grayscale(image: np.ndarray) -> np.ndarray:
    """Convert a BGR/RGB image to single-channel grayscale.

    If the image is already grayscale, it is returned unchanged.
    """
    if len(image.shape) == 3 and image.shape[2] == 3:
        return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return image


def denoise_nlm(image: np.ndarray) -> np.ndarray:
    """Apply Non-Local Means Denoising (great for X-ray speckle/grain noise)."""
    return cv2.fastNlMeansDenoising(
        image,
        h=NLM_H,
        templateWindowSize=NLM_TEMPLATE_WINDOW_SIZE,
        searchWindowSize=NLM_SEARCH_WINDOW_SIZE,
    )


def apply_clahe(image: np.ndarray) -> np.ndarray:
    """Apply Contrast Limited Adaptive Histogram Equalization."""
    clahe = cv2.createCLAHE(
        clipLimit=CLAHE_CLIP_LIMIT,
        tileGridSize=CLAHE_TILE_GRID_SIZE,
    )
    return clahe.apply(image)


def unsharp_mask(
    image: np.ndarray,
    kernel_size: tuple = UNSHARP_KERNEL_SIZE,
    sigma: float = UNSHARP_SIGMA,
    amount: float = UNSHARP_AMOUNT,
    threshold: int = UNSHARP_THRESHOLD,
) -> np.ndarray:
    """Sharpen the image using the unsharp masking technique.

    new = original + amount * (original - blurred), with an optional
    threshold to avoid amplifying low-contrast noise.
    """
    blurred = cv2.GaussianBlur(image, kernel_size, sigma)
    sharpened = float(amount + 1) * image.astype(np.float32) - float(amount) * blurred.astype(np.float32)
    sharpened = np.clip(sharpened, 0, 255).astype(np.uint8)

    if threshold > 0:
        low_contrast_mask = np.absolute(image.astype(np.int16) - blurred.astype(np.int16)) < threshold
        np.copyto(sharpened, image, where=low_contrast_mask)

    return sharpened


def enhance_image(image_bgr: np.ndarray) -> dict:
    """
    Run the full enhancement pipeline on a raw (BGR or grayscale) image.

    Returns a dict containing:
        - original_resized: resized, grayscale version of the input
          (used as the baseline for quality metric comparisons)
        - enhanced: final enhanced grayscale image
    """
    resized = resize_image(image_bgr)
    gray = to_grayscale(resized)

    denoised = denoise_nlm(gray)
    contrast_enhanced = apply_clahe(denoised)
    sharpened = unsharp_mask(contrast_enhanced)

    return {
        "original_resized": gray,
        "enhanced": sharpened,
    }
