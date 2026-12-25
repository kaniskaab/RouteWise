from sqlalchemy import Index, String, UnicodeText, JSON, Unicode, Boolean, Integer, text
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
    rubric: Mapped[str] = mapped_column(
        UnicodeText(),
        default="",
        server_default="",
    )

    category: Mapped[str] = mapped_column(
        Unicode(100),
        default="general",
        server_default="general",
    )

    difficulty: Mapped[str] = mapped_column(
        String(10),
        default="medium",
        server_default="medium",
    )

    split: Mapped[str] = mapped_column(
        String(10),
        default="dev",
        server_default="dev",
    )

    tags: Mapped[list[str]] = mapped_column(
        JSON(),
        default=list,
        server_default="[]",
    )

    version: Mapped[int] = mapped_column(
        Integer(),
        default=1,
        server_default="1",
    )

    is_archived: Mapped[bool] = mapped_column(
        Boolean(),
        default=False,
        server_default=text("0"),
    )