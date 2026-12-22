import asyncio
from typing import Literal

from azure.core.exceptions import AzureError, HttpResponseError
from azure.identity.aio import ManagedIdentityCredential
from azure.keyvault.secrets.aio import SecretClient

from routewise.config import Settings

VaultStatus = Literal[
    "ok",
    "not_configured",
    "access_denied",
    "secret_missing",
    "unavailable",
]

async def check_key_vault(settings: Settings) -> VaultStatus:
    if settings.key_vault_url is None:
        return "not_configured"

    try:
        async with asyncio.timeout(10):
            async with ManagedIdentityCredential() as credential:
                async with SecretClient(
                    vault_url=str(settings.key_vault_url),
                    credential=credential,
                    retry_total=0,
                    logging_enable=False,
                ) as client:
                    secret = await client.get_secret(
                        settings.key_vault_secret_name,
                    )

                    if secret.value is None:
                        return "unavailable"

                    return "ok"

    except HttpResponseError as error:
        if error.status_code == 403:
            return "access_denied"

        if error.status_code == 404:
            return "secret_missing" 

        return "unavailable"

    except (AzureError, TimeoutError):
        return "unavailable"

    