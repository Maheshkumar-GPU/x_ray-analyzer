"""
Pydantic models (schemas) used for API request/response validation.
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class MetricsSchema(BaseModel):
    ssim: float = Field(..., description="Structural Similarity Index (0-1)")
    psnr: float = Field(..., description="Peak Signal-to-Noise Ratio (dB)")
    processing_time_ms: float = Field(..., description="Processing time in milliseconds")


class ClassificationSchema(BaseModel):
    label: str = Field(..., description="Normal or Possible Abnormality")
    confidence: float = Field(..., description="Confidence score (0-1)")


class ProcessedImageResult(BaseModel):
    id: str
    original_filename: str
    original_image_url: str
    enhanced_image_url: str
    metrics: MetricsSchema
    classification: ClassificationSchema
    timestamp: str


class BatchProcessResponse(BaseModel):
    results: List[ProcessedImageResult]


class AssistantExplainRequest(BaseModel):
    image_id: str
    metrics: MetricsSchema
    classification: ClassificationSchema


class AssistantExplainResponse(BaseModel):
    enhancement_explanation: str
    classification_explanation: str
    disclaimer: str


class DashboardStats(BaseModel):
    total_images_processed: int
    average_processing_time_ms: float
    normal_count: int
    abnormal_count: int
    average_confidence: float


class ReportRequest(BaseModel):
    image_id: str


class ErrorResponse(BaseModel):
    detail: str
