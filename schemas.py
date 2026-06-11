from typing import List, Literal, Optional

from pydantic import BaseModel, Field, field_validator


class RequestMessage(BaseModel):
    role: str = "user"
    customer_domain: str = Field(..., min_length=1)
    project_description: str = Field(..., min_length=1)
    supplemental_domains: List[str] = Field(default_factory=list)

    @field_validator("customer_domain", "project_description")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("field cannot be empty")
        return value

    @field_validator("supplemental_domains", mode="before")
    @classmethod
    def normalize_supplemental_domains(cls, value):
        if value is None:
            return []
        if isinstance(value, str):
            items = value.replace(",", "\n").splitlines()
        else:
            items = value
        return [str(item).strip() for item in items if str(item).strip()]


class ChatCompletionRequest(BaseModel):
    messages: List[RequestMessage]
    stream: bool = False

    @field_validator("messages")
    @classmethod
    def require_messages(cls, value: List[RequestMessage]) -> List[RequestMessage]:
        if not value:
            raise ValueError("messages cannot be empty")
        return value


class ResponseMessage(BaseModel):
    role: Literal["assistant"] = "assistant"
    content: str


class ChatCompletionResponseChoice(BaseModel):
    index: int = 0
    message: ResponseMessage
    finish_reason: Optional[str] = "stop"


class ChatCompletionResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    choices: List[ChatCompletionResponseChoice]
    system_fingerprint: str = "crewai-marketing-demo"
