from uuid import UUID

import jwt
from fastapi import HTTPException
from jwt import PyJWKClient
from jwt.exceptions import (
    InvalidTokenError,
    PyJWKClientConnectionError,
    PyJWKClientError,
)
from pydantic import BaseModel

from routewise.config import Settings

from collections.abc import Callable
from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


class Principal(BaseModel):
    tenant_id: UUID
    object_id: UUID

def unauthorized() -> HTTPException:
    return HTTPException(
        status_code=401,
        detail="Invalid or missing access token",
        headers={"WWW-Authenticate": "Bearer"},
    )

class TokenValidator:
    def __init__(self, settings: Settings) -> None:
        self.tenant_id = settings.entra_tenant_id
        self.api_client_id = settings.entra_api_client_id
        self.spa_client_id = settings.entra_spa_client_id

        self.jwks: PyJWKClient | None = None

        if all((
            self.tenant_id,
            self.api_client_id,
            self.spa_client_id,
        )):
            self.jwks = PyJWKClient(
                "https://login.microsoftonline.com/"
                f"{self.tenant_id}/discovery/v2.0/keys",
                cache_jwk_set=True,
                timeout=5,
            )
    def validate(self, token:str) -> Principal:
        if self.jwks is None:
            raise HTTPException(
                status_code=503,
                detail="Authentication is not configured",
            )

        issuer = (
            "https://login.microsoftonline.com/"
            f"{self.tenant_id}/v2.0"
        )

        try:
            signing_key = self.jwks.get_signing_key_from_jwt(token)

            claims = jwt.decode(
                token,
                signing_key.key,
                algorithms=["RS256"],
                audience=str(self.api_client_id),
                issuer=issuer,
                options={
                    "require": [
                        "exp",
                        "iat",
                        "nbf",
                        "iss",
                        "aud",
                        "tid",
                        "oid",
                        "ver",
                    ],
                },
            )
        except PyJWKClientConnectionError:
            raise HTTPException(
                status_code=503,
                detail="Identity signing keys are unavailable",
            ) from None
        except (InvalidTokenError, PyJWKClientError):
            raise unauthorized() from None

        if (
            claims["tid"] != str(self.tenant_id)
            or claims["ver"] != "2.0"
        ):
            raise unauthorized()

        try:
            object_id = UUID(claims["oid"])
        except (ValueError, TypeError, AttributeError):
            raise unauthorized() from None

        scopes = claims.get("scp", "")
        if (
            not isinstance(scopes, str)
            or "access_as_user" not in scopes.split()
        ):
            raise HTTPException(
                status_code=403,
                detail="Required permission is missing",
            )

        if claims.get("azp") != str(self.spa_client_id):
            raise HTTPException(
                status_code=403,
                detail="Calling application is not allowed",
            )

        return Principal(
            tenant_id=self.tenant_id,
            object_id=object_id,
        )

def build_require_user(
        settings: Settings,
) -> Callable[..., Principal]:
    bearer = HTTPBearer(auto_error=False)
    validator = TokenValidator(settings)

    def require_user(
            credentials: Annotated[
                HTTPAuthorizationCredentials | None,
                Depends(bearer),
            ],
    ) -> Principal:
        if credentials is None:
            raise unauthorized()

        return validator.validate(credentials.credentials)

    return require_user