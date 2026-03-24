from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    # Server settings
    port: int = Field(description="The port to run the server on", default=8000)
    is_web_allowed: bool = Field(
        description="Whether to allow web access to the server", default=False
    )
    is_production: bool = Field(
        description="Whether the server is running in production", default=False
    )
    is_google_cloud_trace_enabled: bool = Field(
        description="Whether to enable Google Cloud Trace", default=False
    )
    google_cloud_project: str | None = Field(
        description="The Google Cloud project to use for tracing", default=None
    )
