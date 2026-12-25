from sqlalchemy import Index, String, UnicodeText
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class EvaluationQuestion(Base):
    __tablename__= "evaluation_questions"

    __table_args__= (
        Index(
            "ix_evaluation_questions_owner",
            "tenant_id",
            "owner_id",
        ),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    tenant_id: Mapped[str] = mapped_column(String(36))
    owner_id: Mapped[str] = mapped_column(String(36))

    prompt: Mapped[str] = mapped_column(UnicodeText())
    expected_answer: Mapped[str | None] = mapped_column(
        UnicodeText(),
        nullable=True,
    )