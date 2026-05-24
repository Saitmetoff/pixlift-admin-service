"""Configuration management for the admin service."""

from typing import Any

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Admin service configuration with required security settings."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # Database
    DATABASE_URL: str

    # JWT configuration
    ADMIN_JWT_SECRET: str
    ADMIN_JWT_ISSUER: str

    # FQDN configuration
    USER_APP_FQDN: str
    ADMIN_APP_FQDN: str

    # IP allowlist (CIDR notation)
    IP_ALLOWLIST: list[str] = []

    # Audit logging
    AUDIT_BUCKET_URL: str
    AUDIT_BUCKET_KEY: str

    # Optional settings
    LOG_LEVEL: str = "INFO"
    BCRYPT_COST: int = 12

    @field_validator("DATABASE_URL")
    @classmethod
    def validate_database_url(cls, v: str) -> str:
        """Ensure DATABASE_URL is provided."""
        if not v:
            raise ValueError("DATABASE_URL is required")
        return v

    @field_validator("ADMIN_JWT_SECRET")
    @classmethod
    def validate_admin_jwt_secret(cls, v: str) -> str:
        """Ensure ADMIN_JWT_SECRET is provided."""
        if not v:
            raise ValueError("ADMIN_JWT_SECRET is required")
        return v

    @field_validator("ADMIN_JWT_ISSUER")
    @classmethod
    def validate_admin_jwt_issuer(cls, v: str) -> str:
        """Ensure ADMIN_JWT_ISSUER is provided and matches expected value."""
        if not v:
            raise ValueError("ADMIN_JWT_ISSUER is required")
        if v != "https://admin-api.pixlift.internal":
            raise ValueError(
                "ADMIN_JWT_ISSUER must equal 'https://admin-api.pixlift.internal'"
            )
        return v

    @field_validator("USER_APP_FQDN")
    @classmethod
    def validate_user_app_fqdn(cls, v: str) -> str:
        """Ensure USER_APP_FQDN is provided."""
        if not v:
            raise ValueError("USER_APP_FQDN is required")
        return v

    @field_validator("ADMIN_APP_FQDN")
    @classmethod
    def validate_admin_app_fqdn(cls, v: str) -> str:
        """Ensure ADMIN_APP_FQDN is provided."""
        if not v:
            raise ValueError("ADMIN_APP_FQDN is required")
        return v

    @field_validator("AUDIT_BUCKET_URL")
    @classmethod
    def validate_audit_bucket_url(cls, v: str) -> str:
        """Ensure AUDIT_BUCKET_URL is provided."""
        if not v:
            raise ValueError("AUDIT_BUCKET_URL is required")
        return v

    @field_validator("AUDIT_BUCKET_KEY")
    @classmethod
    def validate_audit_bucket_key(cls, v: str) -> str:
        """Ensure AUDIT_BUCKET_KEY is provided."""
        if not v:
            raise ValueError("AUDIT_BUCKET_KEY is required")
        return v

    @field_validator("BCRYPT_COST")
    @classmethod
    def validate_bcrypt_cost(cls, v: int) -> int:
        """Ensure bcrypt cost is at least 12."""
        if v < 12:
            raise ValueError("BCRYPT_COST must be at least 12")
        return v


_settings: Settings | None = None


def get_settings() -> Settings:
    """Get the singleton settings instance."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
