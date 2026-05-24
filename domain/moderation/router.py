"""Moderation API routes (stub)."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/moderation", tags=["moderation"])


@router.get("/health")
async def moderation_health() -> dict[str, str]:
    """Health check for moderation module."""
    return {"status": "ok", "module": "moderation"}
