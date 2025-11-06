"""Настройки приложения."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application
    environment: str = Field(default="development")
    debug: bool = Field(default=False)
    log_level: str = Field(default="INFO")
    host: str = Field(default="0.0.0.0")
    port: int = Field(default=8000)

    # Database
    database_url: str = Field(
        default="postgresql+asyncpg://keyfory_user:keyfory_password@localhost:5432/keyfory_db"
    )

    # Security
    secret_key: str = Field(default="your-secret-key-change-in-production")
    password_min_length: int = Field(default=8)


@lru_cache
def get_settings() -> Settings:
    """
    Получение настроек приложения (кешированный singleton).

    Returns:
        Settings: Настройки приложения
    """
    return Settings()

