from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, HttpUrl, SecretStr, model_validator

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="ROUTEWISE_",
        extra="ignore",
    )

    env: Literal["local", "test", "production"] = "local"
    web_origin: str = "http://localhost:5173"

    llm_provider: Literal["mock", "compatible"] = "mock"
    llm_base_url: HttpUrl = HttpUrl("https://openrouter.ai/api/v1")
    llm_api_key: SecretStr = SecretStr("")
    llm_timeout_seconds: float = Field(default=30, gt=0, le=120)
    llm_max_retries: int = Field(default=2, ge=0, le=3)

    @model_validator(mode="after")
    def validate_provider(self) -> "Settings":
        if self.llm_provider == "compatible":
            if not self.llm_api_key.get_secret_value().strip():
                raise ValueError("Compatible provider requires an API key")

            if self.llm_base_url.scheme != "https":
                raise ValueError("Compatible provider requires HTTPS")

            if self.llm_base_url.username or self.llm_base_url.password:
                raise ValueError("Do not put credentials in the base URL")

            if self.llm_base_url.query or self.llm_base_url.fragment:
                raise ValueError("Base URL cannot contain a query or fragment")

        return self
