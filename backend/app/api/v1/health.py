from fastapi import APIRouter, HTTPException, Request, status
from redis import Redis
from app.schemas.telemetry import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def get_health(request: Request) -> HealthResponse:
    db_manager = getattr(request.app.state, "db", None)
    redis_url = getattr(request.app.state, "redis_url", None)

    db_status = "up"
    try:
        if db_manager is None:
            raise RuntimeError("Database manager not initialized")
        with db_manager.connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database healthcheck failed: {exc}",
        ) from exc

    redis_status = "up"
    if redis_url:
        try:
            client = Redis.from_url(redis_url, socket_connect_timeout=1.0, socket_timeout=1.0)
            try:
                if not client.ping():
                    redis_status = "degraded"
            finally:
                client.close()
        except Exception:
            redis_status = "degraded"
    else:
        redis_status = "unconfigured"

    env = getattr(request.app.state, "env", "development")
    overall_status = "ok" if db_status == "up" and redis_status == "up" else "degraded"

    return HealthResponse(
        status=overall_status,
        database=db_status,
        redis=redis_status,
        environment=env,
    )
