from typing import Annotated
from fastapi import APIRouter, Depends
from routewise.api.auth import (
    Principal,
    build_require_user
)
from routewise.config import Settings
from routewise.providers.contracts import (
    CompletionRequest,
    CompletionResponse,
)
from routewise.providers.mock import MockProvider

def build_completion_router(settings: Settings) -> APIRouter:
    router = APIRouter()
    require_user = build_require_user(settings)
    provider = MockProvider()

    @router.post(
        "/completions",
        response_model=CompletionResponse,
    )

    async def complete(
        body: CompletionRequest,
        user: Annotated[Principal, Depends(require_user)],
    ) -> CompletionResponse:
        return await provider.complete(body)

    return router