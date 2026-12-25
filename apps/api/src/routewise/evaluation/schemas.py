from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Tag = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=50,
    ),
]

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

    rubric: str = Field(default="", max_length=12000)

    category: str = Field(
        default="general",
        min_length=1,
        max_length=100,
    )
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    split: Literal["dev", "held_out"] = "dev"
    tags: list[Tag] = Field(default_factory=list, max_length=20)

class QuestionResponse(QuestionCreate):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        from_attributes=True,
    )

    id: UUID
    version: int = Field(ge=1)

class QuestionUpdate(QuestionCreate):
    expected_version: int = Field(ge=1, strict=True)

class QuestionPage(BaseModel):
    items: list[QuestionResponse]
    total: int
    limit: int
    offset: int