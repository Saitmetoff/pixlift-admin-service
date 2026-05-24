"""Pixlift Admin Service FastAPI application."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import get_settings
from core.errors import (
    AuditScopeMiddleware,
    HSTSMiddleware,
    IpAllowlistMiddleware,
    OriginGuardMiddleware,
    RequestIdMiddleware,
    SlowAPIMiddleware,
)

settings = get_settings()

app = FastAPI(
    title="Pixlift Admin Service",
    version="0.1.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
)

# ─── Middleware (order matters: last added = first executed) ────────────────

# Audit scope middleware (innermost)
app.add_middleware(AuditScopeMiddleware)

# Rate limiting middleware
app.add_middleware(SlowAPIMiddleware)

# HSTS and security headers
app.add_middleware(HSTSMiddleware)

# Origin guard middleware
app.add_middleware(OriginGuardMiddleware)

# IP allowlist middleware
app.add_middleware(IpAllowlistMiddleware)

# Request ID middleware (outermost)
app.add_middleware(RequestIdMiddleware)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[f"https://{settings.ADMIN_APP_FQDN}"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─── Register Routers ─────────────────────────────────────────────────────

from domain.identities.router import router as identities_router
from domain.moderation.router import router as moderation_router

app.include_router(identities_router)
app.include_router(moderation_router)


@app.get("/api/health")
async def health_check() -> dict[str, str]:
    """Health check endpoint for load balancers and monitoring."""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
