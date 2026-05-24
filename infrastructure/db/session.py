"""Database session management."""

from collections.abc import AsyncGenerator
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from core.config import get_settings


def _ensure_ssl_mode(url: str) -> str:
    """Ensure the database URL has sslmode=require."""
    parsed = urlparse(url)
    query_params = parse_qs(parsed.query)
    
    # Add or override ssl/sslmode parameter
    if "sslmode" not in query_params and "ssl" not in query_params:
        query_params["sslmode"] = ["require"]
    
    new_query = urlencode(query_params, doseq=True)
    return urlunparse(parsed._replace(query=new_query))


settings = get_settings()
database_url = _ensure_ssl_mode(settings.DATABASE_URL)

engine = create_async_engine(
    database_url,
    pool_pre_ping=True,
    echo=False,
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Dependency that provides an async database session."""
    async with AsyncSessionLocal() as session:
        yield session
