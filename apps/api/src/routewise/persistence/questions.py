from uuid import UUID, uuid4

from sqlalchemy import func, or_, select, update

from routewise.evaluation.schemas import (
    QuestionCreate,
    QuestionResponse,
    QuestionPage,
    QuestionUpdate,
)
from routewise.persistence.database import Database
from routewise.persistence.models import EvaluationQuestion

class QuestionNotFound(Exception):
    pass

class QuestionConflict(Exception):
    pass

class QuestionRepository:
    def __init__(self, database: Database) -> None:
        self.database = database

    @staticmethod
    def _owner_filters(tenant_id: UUID, owner_id: UUID):
        return (
            EvaluationQuestion.tenant_id == str(tenant_id),
            EvaluationQuestion.owner_id == str(owner_id),
            EvaluationQuestion.is_archived.is_(False),
        )

    def create(
            self,
            tenant_id: UUID,
            owner_id: UUID,
            body: QuestionCreate,
    ) -> QuestionResponse:
        with self.database.sessions.begin() as session:
            question = EvaluationQuestion(
                id=str(uuid4()),
                tenant_id=str(tenant_id),
                owner_id=str(owner_id),
                **body.model_dump(),
            )

            session.add(question)
            session.flush()

            result = QuestionResponse.model_validate(question)

        return result

    def list_for_owner(
            self,
            tenant_id: UUID,
            owner_id: UUID,
            limit: int,
            offset: int,
            q: str = "",
    ) -> QuestionPage:
        filters = list(self._owner_filters(tenant_id, owner_id))
        search = q.strip()

        if search:
            filters.append(
                or_(
                    EvaluationQuestion.prompt.icontains(
                        search, autoescape=True
                    ),
                    EvaluationQuestion.expected_answer.icontains(
                        search, autoescape=True
                    ),
                    EvaluationQuestion.rubric.icontains(
                        search, autoescape=True
                    ),
                    EvaluationQuestion.category.icontains(
                        search, autoescape=True
                    ),
                )
            )

        with self.database.sessions() as session:
            total = session.scalar(
                select(func.count())
                .select_from(EvaluationQuestion)
                .where(*filters)
            )

            rows = session.scalars(
                select(EvaluationQuestion)
                .where(*filters)
                .order_by(EvaluationQuestion.id)
                .limit(limit)
                .offset(offset)
            ).all()

            return QuestionPage(
                items=[
                    QuestionResponse.model_validate(row)
                    for row in rows
                ],
                total=total or 0,
                limit=limit,
                offset=offset,
            )

    def _change(
            self,
            tenant_id: UUID,
            owner_id: UUID,
            question_id: UUID,
            expected_version: int,
            changes: dict[str, object],
    ) -> QuestionResponse:
        filters = (
            *self._owner_filters(tenant_id, owner_id),
            EvaluationQuestion.id == str(question_id),
        )

        with self.database.sessions.begin() as session:
            result = session.execute(
                update(EvaluationQuestion)
                .where(
                    *filters,
                    EvaluationQuestion.version == expected_version,
                )
                .values(
                    **changes,
                    version=EvaluationQuestion.version + 1,
                )
                .execution_options(synchronize_session=False)
            )

            if result.rowcount != 1:
                existing = session.scalar(
                    select(EvaluationQuestion.id).where(*filters)
                )

                if existing is None:
                    raise QuestionNotFound()

                raise QuestionConflict()

            question = session.scalar(
                select(EvaluationQuestion).where(
                    EvaluationQuestion.id == str(question_id),
                    EvaluationQuestion.tenant_id == str(tenant_id),
                    EvaluationQuestion.owner_id == str(owner_id),
                )
            )

            assert question is not None
            response = QuestionResponse.model_validate(question)

        return response
    
    def update(
            self,
            tenant_id: UUID,
            owner_id: UUID,
            question_id: UUID,
            body: QuestionUpdate,
    ) -> QuestionResponse:
        return self._change(
            tenant_id,
            owner_id,
            question_id,
            body.expected_version,
            body.model_dump(exclude={"expected_version"}),
        )

    def archive(
            self,
            tenant_id: UUID,
            owner_id: UUID,
            question_id: UUID,
            expected_version: int,
    ) -> None:
        self._change(
            tenant_id,
            owner_id,
            question_id,
            expected_version,
            {"is_archived": True},
        )