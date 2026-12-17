from datetime import datetime, timezone
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="IoT Telemetry & Anomaly Engine", version="0.1.0")


class TelemetryReading(BaseModel):
    device_id: str = Field(..., min_length=1, max_length=100)
    metric: str = Field(..., min_length=1, max_length=100)
    value: float
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/api/v1/telemetry", status_code=202)
def ingest_telemetry(reading: TelemetryReading):
    return {
        "accepted": True,
        "device_id": reading.device_id,
        "metric": reading.metric,
        "value": reading.value,
        "timestamp": reading.timestamp.isoformat(),
    }
