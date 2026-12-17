import asyncio
import time

import httpx
from pydantic import BaseModel, Field, ValidationError

from routewise.config import Settings
from routewise.providers.contracts import(
    Attempt,
    CompletionRequest,
    CompletionResponse,
    ProviderError,
    Usage,
)

class WireMessage(BaseModel):
    content: str

class WireChoice(BaseModel):
    message: WireMessage
    finish_reason: str | None = None

class WireResponse(BaseModel):
    model: str
    choices: list[WireChoice] = Field(min_length=1)

def parse_usage(payload: object) -> Usage:
    if not isinstance(payload, dict):
        return Usage()

    raw = payload.get("usage")

    if not isinstance(raw, dict):
        return Usage()

    try:
        return Usage(
            input_tokens=raw.get("prompt_tokens"),
            output_tokens=raw.get("completion_tokens"),
        )
    except ValidationError:
        return Usage()

class CompatibleProvider:
    def __init__(
            self, 
            client: httpx.AsyncClient,
            settings: Settings,
    ) -> None:
        self.client = client
        self.settings = settings

    async def complete(
            self,
            request: CompletionRequest,
    ) -> CompletionResponse:
        started = time.perf_counter()
        attempts: list[Attempt] = []

        url = (
            str(self.settings.llm_base_url).rstrip("/")
            + "/chat/completions"
        )

        for number in range(1, self.settings.llm_max_retries + 2):
            tick = time.perf_counter()
            status_code = None
            usage = Usage()
            error = "invalid_response"
            retryable = False
            delay = min(0.25 * 2 ** (number - 1), 2.0)

            try:
                async with asyncio.timeout(
                    self.settings.llm_timeout_seconds
                ):
                    response = await self.client.post(
                        url, 
                        headers={
                            "Authorization":(
                                "Bearer "
                                + self.settings.llm_api_key.get_secret_value()
                            ),
                        },
                        json={
                            **request.model_dump(),
                            "stream": False,
                        },
                        timeout=self.settings.llm_timeout_seconds,
                        follow_redirects=False,
                    )

                status_code = response.status_code

                try:
                    payload = response.json()
                except ValueError:
                    payload = None

                usage = parse_usage(payload)

                if status_code == 429:
                    error = "rate_limit"
                    retryable = True
                elif status_code == 408 or status_code >= 500:
                    error = "unavailable"
                    retryable = True
                elif status_code in (401, 403):
                    error = "authentication"
                elif status_code >= 400:
                    error = "invalid_request"
                elif 200 <= status_code < 300:
                    try:
                        wire = WireResponse.model_validate(payload)

                        if payload.get("error"):
                            raise ValueError("E,bedded provider error")

                        choice = wire.choices[0]

                        if choice.finish_reason == "error":
                            raise ValueError("Provider generation failed")

                        if payload["choices"][0].get("error"):
                            raise ValueError("Embedded choice error")
                    except (ValidationError, ValueError):
                        error = "invalid_response"
                    else :
                        attempts.append(
                            Attempt(
                                number=number,
                                latency_ms=(
                                    time.perf_counter() - tick
                                ) * 1000,
                                status_code=status_code,
                                usage=usage,
                            )
                        )

                        return CompletionResponse(
                            provider="compatible",
                            model=wire.model,
                            text=choice.message.content,
                            usage=usage,
                            latency_ms=(
                                time.perf_counter() - started
                            ) * 1000,
                            attempts=attempts,
                        )
                retry_after = response.headers.get("Retry-After")

                if retry_after is not None:
                    try:
                        delay = float(retry_after)
                    except ValueError:
                        retryable = False

                    if not 0 <= delay <= 5:
                        retryable = False
            except (httpx.TimeoutException, TimeoutError):
                error = "timeout"
            except httpx.TransportError:
                error = "unavailable"

            attempts.append(
                Attempt(
                    number=number, 
                    latency_ms=(time.perf_counter() - tick) * 1000,
                    status_code=status_code,
                    error=error,
                    usage=usage,
                )
            )

            if not retryable or number > self.settings.llm_max_retries:
                raise ProviderError(error, attempts) from None

            await asyncio.sleep(delay)

        raise AssertionError("Unreachable retry state")

