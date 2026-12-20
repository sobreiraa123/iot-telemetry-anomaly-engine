from datetime import datetime, timezone
from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class TelemetryReadingCreate(BaseModel):
    device_id: str = Field(..., min_length=1, max_length=100)
    metric: str = Field(..., min_length=1, max_length=100)
    value: float
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    metadata: dict[str, Any] = Field(default_factory=dict)


class TelemetryReadingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    time: datetime
    device_id: str
    metric: str
    value: float
    metadata: dict[str, Any]


class HealthResponse(BaseModel):
    status: str
    database: str
    redis: str
    environment: str


class ErrorResponse(BaseModel):
    detail: str
    code: str
