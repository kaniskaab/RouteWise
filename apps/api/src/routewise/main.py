# from typing import Literal

# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from pydantic import BaseModel

# from routewise.config import Settings

# class HealthResponse(BaseModel):
#     status: Literal["ok"]
#     environment: str

# def create_app(settings: Settings | None = None) -> FastAPI:
#     settings = settings if settings is not None else Settings()

#     app = FastAPI(title="RouteWise API", version="0.1.0")

#     app.add_middleware(
#         CORSMiddleware,
#         allow_origins=[settings.web_origin],
#         allow_methods=["GET"],
#         allow_headers=[],
#     )

#     @app.get("/health", response_model=HealthResponse)
#     def health() -> HealthResponse:
#         return HealthResponse(
#             status="ok",
#             environment=settings.env
#         )

#     return app


import os
from functools import lru_cache
from typing import Literal

import fastapi
from azure.monitor.opentelemetry import configure_azure_monitor
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from routewise.config import Settings
from routewise.api.completions import build_completion_router
from routewise.api.diagnostics import build_diagnostics_router



@lru_cache(maxsize=1)
def configure_telemetry() -> None:
    connection_string = os.getenv(
        "APPLICATIONINSIGHTS_CONNECTION_STRING"
    )

    if connection_string:
        configure_azure_monitor(
            connection_string=connection_string,
            sampling_ratio=1.0,
            enable_live_metrics=False
        )

class HealthResponse(BaseModel):
    status: Literal["ok"]
    environment: str

def create_app(
        settings: Settings | None = None,
) -> fastapi.FastAPI:
    settings = settings if settings is not None else Settings()

    if settings.env == "production":
        configure_telemetry()

    app = fastapi.FastAPI(
        title="RouteWise API",
        version="0.1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.web_origin],
        allow_methods=["GET", "POST"],
        allow_headers=["Authorization", "Content-Type"], 
    )

    @app.get("/health", response_model=HealthResponse)
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            environment=settings.env
        )

    app.include_router(build_completion_router(settings))
    app.include_router(build_diagnostics_router(settings))
    return app
