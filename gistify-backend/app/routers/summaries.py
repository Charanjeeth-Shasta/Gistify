from fastapi import APIRouter, Depends, HTTPException, status

from app.dependencies import get_current_user
from app.models.user import UserInDB

router = APIRouter(prefix="/summaries", tags=["Summaries"])


@router.post("/", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def generate_summary(
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 3 — Gemini 1.5 Flash summarization with structured output
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.get("/history", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def get_summary_history(
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 3 — Retrieve user's past summaries from MongoDB
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")


@router.get("/{summary_id}", status_code=status.HTTP_501_NOT_IMPLEMENTED)
async def get_summary(
    summary_id: str,
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    # TODO: Phase 3 — Retrieve a single summary by ID
    raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="Not implemented yet.")
