from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

class QuestionCreate(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    prompt: str = Field(min_length=1, max_length=12000)
    expected_answer: str | None = Field(
        default=None,
        max_length=12000,
    )

class QuestionResponse(QuestionCreate):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        from_attributes=True,
    )

    id: UUID