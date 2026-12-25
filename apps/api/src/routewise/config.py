from typing import Literal
from uuid import UUID

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, HttpUrl, SecretStr, model_validator

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="ROUTEWISE_",
        extra="ignore",
    )

    env: Literal["local", "test", "production"] = "local"
    web_origin: str = "http://localhost:5173"

    entra_tenant_id: UUID | None = None
    entra_api_client_id: UUID | None = None
    entra_spa_client_id: UUID | None = None
    database_url: SecretStr | None = None

    key_vault_url: HttpUrl | None = None
    key_vault_secret_name: str = Field(
        default="day4-demo",
        min_length=1
    )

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

    @model_validator(mode="after")
    def validate_key_vault(self) -> "Settings":
        url = self.key_vault_url

        if url is not None:
            if (
                url.scheme != "https"
                or not (url.host or "").endswith(".vault.azure.net")
                or url.username
                or url.password
                or url.query
                or url.fragment
                or url.path not in ("", "/")
                or url.port not in (None, 443)
            ):
                raise ValueError(
                    "Key Vault URL must be an Azure public-cloud vault HTTPS URL"
                )

        return self
