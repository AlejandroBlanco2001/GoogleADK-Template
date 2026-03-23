from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    port: int = Field(description="The port to run the server on", default=8000)
    is_web_allowed: bool = Field(
        description="Whether to allow web access to the server", default=False
    )
