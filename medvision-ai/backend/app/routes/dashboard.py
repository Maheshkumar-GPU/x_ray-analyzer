"""
Dashboard Route
------------------
GET /api/dashboard

Returns aggregate statistics across all images processed in this
server session:
  - total images processed
  - average processing time (ms)
  - classification statistics (Normal vs Possible Abnormality counts)
  - average confidence score
"""

from fastapi import APIRouter

from app.models.schemas import DashboardStats
from app.services import storage

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])


@router.get("", response_model=DashboardStats)
async def get_dashboard_stats():
    """Return aggregate dashboard statistics."""
    return storage.get_dashboard_stats()
