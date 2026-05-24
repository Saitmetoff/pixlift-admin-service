"""Authentication utilities (stub - implemented in Wave 2)."""

from fastapi import Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from infrastructure.db.session import get_db


async def get_current_admin(db: AsyncSession = Depends(get_db)):
    """Stub: Get the current authenticated admin user."""
    raise HTTPException(status_code=501, detail="Authentication not implemented")
