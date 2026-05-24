"""Audit log client for WORM storage (stub)."""


class AuditLogClient:
    """Client for writing audit logs to WORM object storage."""
    
    def __init__(self, bucket_url: str, bucket_key: str):
        self.bucket_url = bucket_url
        self.bucket_key = bucket_key
    
    async def write_log(self, log_entry: dict) -> None:
        """Stub: Write an audit log entry to WORM storage."""
        pass
