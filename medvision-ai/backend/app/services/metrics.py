"""
Quality Metrics
----------------
Computes objective image-quality metrics comparing the original
(resized/grayscale) image to the enhanced image:

- SSIM (Structural Similarity Index)
- PSNR (Peak Signal-to-Noise Ratio)

Processing time is measured by the caller (enhancement route) and passed
through here purely for packaging into a single response dict.
"""

import numpy as np
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr


def compute_ssim(original: np.ndarray, enhanced: np.ndarray) -> float:
    """Compute the Structural Similarity Index between two grayscale images."""
    score = ssim(original, enhanced, data_range=255)
    return round(float(score), 4)


def compute_psnr(original: np.ndarray, enhanced: np.ndarray) -> float:
    """Compute the Peak Signal-to-Noise Ratio (in dB) between two grayscale images."""
    score = psnr(original, enhanced, data_range=255)
    # PSNR can be 'inf' for identical images; cap for JSON serialization.
    if np.isinf(score):
        score = 100.0
    return round(float(score), 4)


def compute_metrics(original: np.ndarray, enhanced: np.ndarray, processing_time_ms: float) -> dict:
    """Bundle SSIM, PSNR and processing time into a single dict."""
    return {
        "ssim": compute_ssim(original, enhanced),
        "psnr": compute_psnr(original, enhanced),
        "processing_time_ms": round(float(processing_time_ms), 2),
    }
