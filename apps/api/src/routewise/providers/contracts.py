from typing import Literal, Protocol

from pydantic import BaseModel, ConfigDict, Field

class Message(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)

class CompletionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    model: str = Field(min_length=1)
    messages: list[Message] = Field(min_length=1)
    max_tokens: int = Field(default=256, ge=1, le=8192)

class Usage(BaseModel):
    input_tokens: int | None = Field(default=None, ge=0, strict=True)
    output_tokens: int | None = Field(default=None, ge=0, strict=True)

class Attempt(BaseModel):
    number: int
    latency_ms: float
    status_code: int | None = None
    error: str | None = None
    usage: Usage = Field(default_factory=Usage)

class CompletionResponse(BaseModel):
    provider: str
    model: str
    text: str
    usage: Usage
    latency_ms: float
    attempts: list[Attempt]

class ProviderError(Exception):
    def __init__(self, code: str, attempts: list[Attempt]) -> None:
        super().__init__(code)
        self.code = code
        self.attempts = attempts

class CompletionProvider(Protocol):
    async def complete(
            self,
            request: CompletionRequest,
    ) -> CompletionResponse: ...