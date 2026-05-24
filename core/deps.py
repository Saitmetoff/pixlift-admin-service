"""Dependency injection utilities (stub)."""

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from infrastructure.db.session import get_db


async def get_current_admin_user(db: AsyncSession = Depends(get_db)):
    """Stub: Dependency for getting the current authenticated admin."""
    pass
