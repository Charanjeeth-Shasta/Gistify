from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_current_user
from app.models.user import UserInDB

router = APIRouter(prefix="/qa", tags=["QA"])


@router.post("/", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def ask_question(
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 4 — RAG pipeline: embed question → Qdrant search → Gemini answer
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.get("/history/{document_id}", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def get_chat_history(
    document_id: str,
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 4 — Retrieve chat history for a document from MongoDB
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.delete("/history/{document_id}", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def clear_chat_history(
    document_id: str,
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 4 — Clear chat history for a document
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")
