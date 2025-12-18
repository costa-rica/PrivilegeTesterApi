"""
Configuration settings for the PrivilegeTesterApi application.
Loads environment variables from .env file.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    name_app: str = "PrivilegeTesterApi"
    path_project_resources: str
    path_home: str
    path_and_filename_syslog: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False
    )


# Global settings instance
settings = Settings()
