import asyncio
import httpx
import pytest

from routewise.providers.contracts import (
    CompletionRequest,
    CompletionProvider,
)
from routewise.providers.mock import MockProvider

from routewise.config import Settings
from routewise.providers.compatible import CompatibleProvider
from routewise.providers.contracts import ProviderError

def make_request() -> CompletionRequest:
    return CompletionRequest(
        model="test-model",
        messages=[
            {"role":"user", "content":"Explain Model Routing"},
        ],
    )

def test_mock_provider() -> None:
    provider: CompletionProvider = MockProvider()

    result = asyncio.run(provider.complete(make_request()))

    assert result.provider == "mock"
    assert result.model == "test-model"
    assert result.text == "Mock response: the provider interface works."
    assert result.usage.input_tokens is None
    assert result.usage.output_tokens is None
    assert len(result.attempts) == 1

def successful_payload() -> dict:
    return {
        "model": "test-model",
        "choices": [
            {
                "message": {"content": "Hello from the provider"},
                "finish_reason": "stop",
            }
        ],
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 5,
        },
    }

def run_adapter(handler):
    async def run():
        settings = Settings(
            llm_provider="compatible",
            llm_api_key="fake-test-key",
            llm_base_url="https://example.test/v1",
        )

        async with httpx.AsyncClient(
            transport=httpx.MockTransport(handler)
        ) as client:
            provider = CompatibleProvider(client, settings)
            return await provider.complete(make_request())

    return asyncio.run(run())

def test_compatible_success() -> None:
    def handler(request):
        assert request.url.path == "/v1/chat/completions"
        assert request.headers["Authorization"] == "Bearer fake-test-key"
        return httpx.Response(200, json=successful_payload())

    result = run_adapter(handler)

    assert result.text == "Hello from the provider"
    assert result.usage.input_tokens == 10
    assert result.usage.output_tokens == 5
    assert len(result.attempts) == 1

def test_missing_usage_is_uknown() -> None:
    body = successful_payload()
    del body["usage"]

    result = run_adapter(
        lambda request: httpx.Response(200, json=body)
    )

    assert result.usage.input_tokens is None
    assert result.usage.output_tokens is None

def test_rate_limit_then_success() -> None:
    calls = 0

    def handler(request):
        nonlocal calls
        calls += 1

        if calls == 1:
            return httpx.Response(
                429,
                headers={"Retry-After": "0"},
            )

        return httpx.Response(200, json=successful_payload())

    result = run_adapter(handler)

    assert calls == 2
    assert result.attempts[0].error == "rate_limit"
    assert result.attempts[0].usage.input_tokens is None
    assert result.attempts[1].error is None

def test_retry_limit() -> None:
    def handler(request):
        return httpx.Response(
            503,
            headers={"Retry-After": "0"},
        )

    with pytest.raises(ProviderError) as raised:
        run_adapter(handler)

    assert raised.value.code == "unavailable"
    assert len(raised.value.attempts) == 3

def test_timeout_is_not_retried() -> None:
    def handler(request):
        raise httpx.ReadTimeout("Simulated timeout", request=request)

    with pytest.raises(ProviderError) as raised:
        run_adapter(handler)

    assert raised.value.code == "timeout"
    assert len(raised.value.attempts) == 1

def test_authentication_error_is_safe() -> None:
    def handler(request):
        return httpx.Response(
            401,
            json={"error": "Sensitive upstream details"},
        )

    with pytest.raises(ProviderError) as raised:
        run_adapter(handler)

    assert raised.value.code == "authentication"
    assert len(raised.value.attempts) == 1
    assert "Sensitive" not in str(raised.value)

def test_malformed_response() -> None:
    with pytest.raises(ProviderError) as raised:
        run_adapter(
            lambda request: httpx.Response(200, json={"choices": []})
        )

    assert raised.value.code == "invalid_response"

def test_factory_defaults_to_mock() -> None:
    from routewise.providers.factory import build_provider

    async def run():
        async with httpx.AsyncClient() as client:
            provider = build_provider(
                Settings(llm_provider="mock"),
                client,
            )

            return await provider.complete(make_request())

        result = asyncio.run(run())

        assert result.provider == "mock"