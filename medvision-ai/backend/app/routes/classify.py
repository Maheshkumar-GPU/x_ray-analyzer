"""
Classify / AI Assistant Route
--------------------------------
POST /api/assistant/explain

Given a previously-processed image's metrics + classification, returns
plain-language explanations for:
  - the enhancement results (SSIM/PSNR/processing time)
  - the classification result (label + confidence)

Also returns the mandatory disclaimer text.

This endpoint uses simple templated/rule-based natural-language generation
so it requires no external LLM API key - perfect for offline hackathon
demos. It can be swapped for a call to the Anthropic API if desired.
"""

from fastapi import APIRouter, HTTPException

from app.models.schemas import AssistantExplainRequest, AssistantExplainResponse
from app.config import DISCLAIMER_TEXT
from app.services import storage

router = APIRouter(prefix="/api/assistant", tags=["AI Assistant"])


def _explain_enhancement(metrics: dict) -> str:
    ssim = metrics["ssim"]
    psnr = metrics["psnr"]
    time_ms = metrics["processing_time_ms"]

    if ssim >= 0.9:
        ssim_text = "The enhanced image preserved almost all structural details from the original."
    elif ssim >= 0.7:
        ssim_text = "The enhanced image preserved most structural details, with some local changes from denoising and sharpening."
    else:
        ssim_text = "The enhancement made noticeable structural changes - review both images closely to ensure no important details were lost."

    if psnr >= 30:
        psnr_text = "Noise levels are low relative to the signal, indicating a clean enhancement."
    elif psnr >= 20:
        psnr_text = "Noise levels are moderate; denoising improved clarity but some grain may remain."
    else:
        psnr_text = "Noise levels are relatively high; consider re-capturing the image if quality is critical."

    return (
        f"SSIM score of {ssim:.3f}: {ssim_text} "
        f"PSNR of {psnr:.2f} dB: {psnr_text} "
        f"The full enhancement pipeline (denoising, contrast enhancement, "
        f"and sharpening) completed in {time_ms:.2f} ms."
    )


def _explain_classification(classification: dict) -> str:
    label = classification["label"]
    confidence = classification["confidence"]
    confidence_pct = confidence * 100

    if confidence_pct >= 85:
        confidence_text = "high confidence"
    elif confidence_pct >= 60:
        confidence_text = "moderate confidence"
    else:
        confidence_text = "low confidence"

    if label == "Normal":
        body = (
            f"The AI model classified this X-ray as '{label}' with {confidence_text} "
            f"({confidence_pct:.1f}%). No significant abnormal patterns were detected "
            f"by the model in this enhanced image."
        )
    else:
        body = (
            f"The AI model flagged this X-ray as '{label}' with {confidence_text} "
            f"({confidence_pct:.1f}%). This suggests the model detected patterns "
            f"that may warrant closer review by a qualified clinician."
        )

    return body


@router.post("/explain", response_model=AssistantExplainResponse)
async def explain_results(payload: AssistantExplainRequest):
    """Generate explanations for enhancement metrics and classification result."""
    record = storage.get_record(payload.image_id)
    if record is None:
        raise HTTPException(status_code=404, detail="Image record not found.")

    metrics = payload.metrics.model_dump()
    classification = payload.classification.model_dump()

    return {
        "enhancement_explanation": _explain_enhancement(metrics),
        "classification_explanation": _explain_classification(classification),
        "disclaimer": DISCLAIMER_TEXT,
    }
