from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("/", summary="Health check")
async def health_check() -> dict:
    """Returns API health status. Used by Koyeb health checks and cron-job.org keep-alive."""
    return {"status": "ok", "version": "2.0.0"}
