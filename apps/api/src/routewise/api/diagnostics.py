from typing import Annotated

from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel

from routewise.api.auth import Principal, build_require_user
from routewise.config import Settings
from routewise.services import key_vault

class VaultCheckResponse(BaseModel):
    status: key_vault.VaultStatus

def build_diagnostics_router(settings: Settings) -> APIRouter:
    router = APIRouter()
    require_user = build_require_user(settings)

    @router.post(
        "/diagnostics/key-vault",
        response_model=VaultCheckResponse,
    )
    async def check_vault(
        response: Response,
        user: Annotated[Principal, Depends(require_user)],
    ) -> VaultCheckResponse:
        result = await key_vault.check_key_vault(settings)

        response.headers["Cache-Control"] = "no-store"

        if result != "ok":
            response.status_code = 503

        return VaultCheckResponse(status=result)

    return router