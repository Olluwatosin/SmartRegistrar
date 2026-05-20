"""Application configuration using Pydantic Settings."""

from functools import lru_cache
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        env_prefix="",
    )

    # App
    app_name: str = "DROS API"
    app_env: Literal["development", "staging", "production"] = "development"
    secret_key: str = Field(
        default="change_me_in_production",
        description="Secret key for JWT signing",
        validation_alias="SECRET_KEY",
    )
    debug: bool = True

    # JWT
    jwt_access_ttl_min: int = Field(default=15, description="Access token TTL in minutes")
    jwt_refresh_ttl_days: int = Field(default=7, description="Refresh token TTL in days")
    jwt_algorithm: str = "HS256"

    # Database
    database_url: str = Field(
        default="postgresql+psycopg://user:password@localhost:5432/dros",
        description="PostgreSQL connection URL",
        validation_alias="DATABASE_URL",
    )
    db_pool_size: int = 10
    db_max_overflow: int = 20

    # Redis
    redis_url: str = Field(
        default="redis://localhost:6379/0", 
        description="Redis connection URL",
        validation_alias="REDIS_URL",
    )

    # Storage (S3-compatible)
    s3_endpoint: str = Field(
        default="https://nyc3.digitaloceanspaces.com",
        description="S3-compatible endpoint",
    )
    s3_bucket: str = Field(default="dros-uploads", description="S3 bucket name")
    s3_access_key: str = Field(default="", description="S3 access key")
    s3_secret_key: str = Field(default="", description="S3 secret key")
    s3_region: str = "nyc3"

    # Email
    email_from: str = Field(default="noreply@jbu.edu.ng", description="Default sender email")
    smtp_host: str = Field(default="smtp.sendgrid.net", description="SMTP host")
    smtp_port: int = Field(default=587, description="SMTP port")
    smtp_user: str = Field(default="apikey", description="SMTP username")
    smtp_pass: str = Field(default="", description="SMTP password")
    smtp_use_tls: bool = True

    # SMS
    sms_provider: Literal["termii", "africas_talking"] = Field(
        default="termii",
        description="SMS provider",
    )
    termii_api_key: str = Field(default="", description="Termii API key")
    termii_api_url: str = "https://api.ng.termii.com/api/sms/send"

    # General
    timezone: str = Field(default="Africa/Lagos", description="Application timezone")
    base_url: str = Field(
        default="http://localhost:8000",
        description="Base URL for absolute links",
    )
    enable_ai_features: bool = Field(
        default=False,
        description="Enable AI-assist features (Phase 2)",
    )

    # Security
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    rate_limit_per_minute: int = 60


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()

