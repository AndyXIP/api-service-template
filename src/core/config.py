from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore")

    app_name: str = "service-template"
    environment: Literal["local", "staging", "production"] = "local"
    log_level: str = "INFO"
    cors_origins: list[str] = []
    debug: bool = False
    enable_docs: bool = False  # /docs, /redoc and /openapi.json


@lru_cache
def get_settings() -> Settings:
    return Settings()
