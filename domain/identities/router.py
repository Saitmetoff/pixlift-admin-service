"""Identity management API routes (stub)."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/identities", tags=["identities"])


@router.get("/health")
async def identities_health() -> dict[str, str]:
    """Health check for identities module."""
    return {"status": "ok", "module": "identities"}
