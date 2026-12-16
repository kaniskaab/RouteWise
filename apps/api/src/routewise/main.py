from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from routewise.config import Settings

class HealthResponse(BaseModel):
    status: Literal["ok"]
    environment: str

def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings if settings is not None else Settings()

    app = FastAPI(title="RouteWise API", version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.web_origin],
        allow_methods=["GET"],
        allow_headers=[],
    )

    @app.get("/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            environment=settings.env
        )

    return app