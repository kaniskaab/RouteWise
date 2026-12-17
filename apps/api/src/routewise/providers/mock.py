from routewise.providers.contracts import (
    Attempt,
    CompletionRequest,
    CompletionResponse,
    Usage,
)

class MockProvider:
    async def complete(
            self, 
            request: CompletionRequest,
    ) -> CompletionResponse:
        return CompletionResponse(
            provider="mock",
            model=request.model,
            text="Mock response: the provider interface works.",
            usage=Usage(),
            latency_ms=0,
            attempts=[
                Attempt(number=1, latency_ms=0),
            ],
        )