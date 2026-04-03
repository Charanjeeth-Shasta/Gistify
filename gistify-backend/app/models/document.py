from datetime import datetime

from pydantic import BaseModel


class DocumentResponse(BaseModel):
    document_id: str
    title: str
    format: str
    page_count: int
    word_count: int
    chunk_count: int
    uploaded_at: datetime
