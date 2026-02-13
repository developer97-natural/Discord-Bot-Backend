from pydantic import BaseModel
from typing import Optional


class HealthResponse(BaseModel):
    """Schema for health check response."""
    status: str
    service: str = "backend"
    message: Optional[str] = None
