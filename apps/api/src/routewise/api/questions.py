from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, Request

from routewise.api.auth import Principal, build_require_user
from routewise.config import Settings
from routewise.evaluation.schemas import (
    QuestionCreate,
    QuestionResponse,
)
from routewise.persistence.database import Database
from routewise.persistence.questions import QuestionRepository

def build_question_router(settings: Settings) -> APIRouter:
    router = APIRouter(prefix="/questions", tags=["questions"])
    require_user = build_require_user(settings)

    def get_repository(request: Request) -> QuestionRepository:
        database: Database | None = request.app.state.database

        if database is None:
            raise HTTPException(
                status_code=503,
                detail="Database is not configured",
            )

        return QuestionRepository(database)

    @router.post("", response_model=QuestionResponse, status_code=201)
    def create_question(
        body: QuestionCreate,
        user: Annotated[Principal, Depends(require_user)],
        repository: Annotated[
            QuestionRepository,
            Depends(get_repository),
        ],
    ) -> QuestionResponse:
        return repository.create(
            user.tenant_id,
            user.object_id,
            body,
        )

    @router.get("", response_model=list[QuestionResponse])
    def list_questions(
        user: Annotated[Principal, Depends(require_user)],
        repository: Annotated[
            QuestionRepository,
            Depends(get_repository),
        ],
        limit: Annotated[int, Query(ge=1, le=100)] = 50,
        offset: Annotated[int, Query(ge=0)] = 0,
    ) -> list[QuestionResponse]:
        return repository.list_for_owner(
            user.tenant_id,
            user.object_id,
            limit,
            offset,
        )

    return router

    