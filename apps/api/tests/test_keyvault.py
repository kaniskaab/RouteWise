import asyncio
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock

import pytest
from azure.core.exceptions import HttpResponseError

from routewise.config import Settings
from routewise.services import key_vault


@pytest.mark.parametrize(
    ("failure", "expected"),
    [
        (None, "ok"),
        (403, "access_denied"),
        (404, "secret_missing"),
        (500, "unavailable"),
        ("timeout", "unavailable"),
    ],
)
def test_secret_reader(monkeypatch, failure, expected):
    credential = AsyncMock()
    credential.__aenter__.return_value = credential

    client = AsyncMock()
    client.__aenter__.return_value = client

    if failure == "timeout":
        client.get_secret.side_effect = TimeoutError()
    elif isinstance(failure, int):
        error = HttpResponseError(message="Simulated Azure failure")
        error.status_code = failure
        client.get_secret.side_effect = error
    else:
        client.get_secret.return_value = SimpleNamespace(
            value="test-value-must-not-be-returned",
        )

    credential_factory = MagicMock(return_value=credential)
    client_factory = MagicMock(return_value=client)

    monkeypatch.setattr(
        key_vault,
        "ManagedIdentityCredential",
        credential_factory,
    )
    monkeypatch.setattr(
        key_vault,
        "SecretClient",
        client_factory,
    )

    settings = Settings(
        env="test",
        llm_provider="mock",
        key_vault_url="https://example.vault.azure.net/",
        key_vault_secret_name="day4-demo",
    )

    result = asyncio.run(key_vault.check_key_vault(settings))

    assert result == expected
    credential_factory.assert_called_once_with()
    client.get_secret.assert_awaited_once_with("day4-demo")
    client.__aexit__.assert_awaited_once()
    credential.__aexit__.assert_awaited_once()