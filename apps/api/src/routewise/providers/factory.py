import httpx

from routewise.config import Settings
from routewise.providers.compatible import CompatibleProvider
from routewise.providers.contracts import CompletionProvider
from routewise.providers.mock import MockProvider

def build_provider(
        settings: Settings,
        client: httpx.AsyncClient,
) -> CompletionProvider:
    if settings.llm_provider == "mock":
        return MockProvider()

    return CompatibleProvider(client, settings)