"""Typed application settings read from environment variables.

Only settings the skeleton needs live here. No secret is required to start,
test, or build the app (constitution C5, C19). Provider and Facebook keys are
added by the cards that use them.
"""

from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings.

    `app_env` is required: a missing `APP_ENV` fails at startup with an error
    that names the setting. Tests build `Settings(...)` explicitly.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: Literal["local", "test", "production"]
    log_level: str = "INFO"
    app_host: str = "0.0.0.0"
    app_port: int = Field(default=8000, ge=1, le=65535)


def get_settings() -> Settings:
    """Load settings from the environment (and a local `.env`, if present)."""
    return Settings()  # type: ignore[call-arg]
