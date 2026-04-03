from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    user = "user"
    assistant = "assistant"


class Message(BaseModel):
    role: MessageRole
    content: str
    timestamp: datetime


class QARequest(BaseModel):
    document_id: str
    question: str = Field(..., max_length=500)


class ChatHistory(BaseModel):
    document_id: str
    messages: list[Message]
