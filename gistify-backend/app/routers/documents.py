from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_current_user
from app.models.user import UserInDB

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.post("/upload", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def upload_document(
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 2 — PDF/DOCX extraction, chunking, embedding, Qdrant upsert
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.get("/", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def list_documents(
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 2 — Fetch user's documents from MongoDB
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.delete("/{document_id}", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def delete_document(
    document_id: str,
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 2 — Delete document from MongoDB and Qdrant
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")
