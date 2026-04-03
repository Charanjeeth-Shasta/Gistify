from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class SummaryType(str, Enum):
    concise = "concise"
    analytical = "analytical"
    comprehensive = "comprehensive"


class SummaryRequest(BaseModel):
    document_id: str
    summary_type: SummaryType


class SummaryResponse(BaseModel):
    summary_id: str
    document_id: str
    summary_type: SummaryType
    content: str
    advantages: list[str]
    disadvantages: list[str]
    word_count: int
    created_at: datetime


class SummaryHistoryItem(BaseModel):
    summary_id: str
    document_id: str
    title: str
    summary_type: SummaryType
    preview: str
    created_at: datetime
