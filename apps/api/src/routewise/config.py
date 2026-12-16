from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="ROUTEWISE_",
        extra="ignore",
    )

    env: Literal["local", "test", "production"] = "local"
    web_origin: str = "http://localhost:5173"