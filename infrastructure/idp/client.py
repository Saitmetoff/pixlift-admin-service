"""Identity provider client (stub)."""


class IdpClient:
    """Client for interacting with the identity provider."""
    
    async def verify_admin_token(self, token: str) -> dict:
        """Stub: Verify an admin authentication token."""
        pass
    
    async def get_admin_profile(self, admin_id: str) -> dict:
        """Stub: Retrieve admin profile from IDP."""
        pass
