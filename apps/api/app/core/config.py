from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Kairo API"
    app_version: str = "0.0.1"
    environment: Literal["development", "testing", "production"] = "development"
    debug: bool = False
    model_config= SettingsConfigDict(env_prefix="KAIRO_", env_file=".env", env_file_encoding="utf-8")


