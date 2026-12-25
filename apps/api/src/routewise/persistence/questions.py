from uuid import UUID, uuid4

from sqlalchemy import select

from routewise.evaluation.schemas import (
    QuestionCreate,
    QuestionResponse,
)
from routewise.persistence.database import Database
from routewise.persistence.models import EvaluationQuestion

class QuestionRepository:
    def __init__(self, database: Database) -> None:
        self.database = database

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
                prompt=body.prompt,
                expected_answer=body.expected_answer,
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
    ) -> list[QuestionResponse]:
        statement = (
            select(EvaluationQuestion)
            .where(
                EvaluationQuestion.tenant_id == str(tenant_id),
                EvaluationQuestion.owner_id == str(owner_id),
            )
            .order_by(EvaluationQuestion.id)
            .limit(limit)
            .offset(offset)
        )

        with self.database.sessions() as session:
            questions = session.scalars(statement).all()

            return [
                QuestionResponse.model_validate(question)
                for question in questions
            ]