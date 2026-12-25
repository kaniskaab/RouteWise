from uuid import uuid4

from routewise.evaluation.schemas import QuestionCreate
from routewise.persistence.database import Database
from routewise.persistence.models import Base
from routewise.persistence.questions import QuestionRepository

def test_question_survives_reopening_database(tmp_path):
    database_url = f"sqlite+pysqlite:///{(tmp_path / 'test,db').as_posix()}"
    tenant_id = uuid4()
    owner_id = uuid4()

    database = Database(database_url)

    try:
        Base.metadata.create_all(database.engine)
        repository = QuestionRepository(database)

        created = repository.create(
            tenant_id,
            owner_id,
            QuestionCreate(
                prompt="What is model routing?",
                expected_answer="Choosing a model for a request.",
                rubric="Mentions choosing a model based on request needs.",
                category="routing",
                difficulty="easy",
                split="held_out",
                tags=["routing", "fundamentals"],
            ),
        )
    finally:
        database.close()

    reopened = Database(database_url)

    try:
        repository = QuestionRepository(reopened)
        questions = repository.list_for_owner(
            tenant_id,
            owner_id,
            limit=50,
            offset=0,
        ).items

        assert [question.id for question in questions] == [created.id]
        assert questions[0].prompt == "What is model routing?"
        assert questions[0].rubric == (
            "Mentions choosing a model based on request needs."
        )
        assert questions[0].category == "routing"
        assert questions[0].difficulty == "easy"
        assert questions[0].split == "held_out"
        assert questions[0].tags == ["routing", "fundamentals"]

        assert repository.list_for_owner(
            tenant_id,
            uuid4(),
            limit=50,
            offset=0,
        ).items == []

        assert repository.list_for_owner(
            uuid4(),
            owner_id,
            limit=50,
            offset=0,
        ).items == []
    finally:
        reopened.close()