from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Request, Response

from routewise.api.auth import Principal, build_require_user
from routewise.config import Settings
from routewise.evaluation.schemas import (
    QuestionCreate,
    QuestionResponse,
    QuestionPage,
    QuestionUpdate,
)
from routewise.persistence.database import Database
from routewise.persistence.questions import QuestionRepository, QuestionConflict, QuestionNotFound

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

    @router.get("", response_model=QuestionPage)
    def list_questions(
        user: Annotated[Principal, Depends(require_user)],
        repository: Annotated[
            QuestionRepository,
            Depends(get_repository),
        ],
        limit: Annotated[int, Query(ge=1, le=100)] = 10,
        offset: Annotated[int, Query(ge=0)] = 0,
        q: Annotated[str, Query(max_length=200)] = "",
    ) -> QuestionPage:
        return repository.list_for_owner(
            user.tenant_id,
            user.object_id,
            limit,
            offset,
            q,
        )

    @router.put("/{question_id}", response_model=QuestionResponse)
    def update_question(
        question_id: UUID,
        body: QuestionUpdate,
        user: Annotated[Principal, Depends(require_user)],
        repository: Annotated[
            QuestionRepository, Depends(get_repository)
        ],
    ) -> QuestionResponse:
        try:
            return repository.update(
                user.tenant_id,
                user.object_id,
                question_id,
                body,
            )
        except QuestionNotFound:
            raise HTTPException(
                status_code=404,
                detail="Question not found."
            ) from None
        except QuestionConflict:
            raise HTTPException(
                status_code=409,
                detail="Question changed. Reload before editing again."
            ) from None

    @router.delete("/{question_id}", status_code=204)
    def archive_question(
        question_id: UUID,
        user: Annotated[Principal, Depends(require_user)],
        repository: Annotated[
            QuestionRepository, Depends(get_repository)
        ],
        expected_version: Annotated[int, Query(ge=1)],
    ) -> Response:
        try:
            repository.archive(
                user.tenant_id,
                user.object_id,
                question_id,
                expected_version,
            )
        except QuestionNotFound:
            raise HTTPException(
                status_code=404,
                detail="Question not found",
            ) from None
        except QuestionConflict:
            raise HTTPException(
                status_code=409,
                detail="Question changed. Reload before archiving."
            ) from None

        return Response(status_code=204)

    return router

    