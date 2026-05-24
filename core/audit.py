"""Audit logging utilities (stub - implemented in Wave 3)."""

from typing import Any


async def log_admin_action(
    admin_id: str,
    action: str,
    resource_type: str,
    resource_id: str,
    details: dict[str, Any] | None = None,
) -> None:
    """Stub: Log an admin action to the audit trail."""
    pass
