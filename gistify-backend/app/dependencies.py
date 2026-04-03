from fastapi import HTTPException, Request, status

from app.database import users_collection
from app.models.user import UserInDB
from app.utils.jwt import verify_token

_COOKIE_NAME = "gistify_token"


async def get_current_user(request: Request) -> UserInDB:
    """FastAPI dependency that reads the httpOnly cookie and returns the authenticated user.

    Raises:
        HTTPException 401: if the cookie is missing, the token is invalid/expired,
                           or the user no longer exists in MongoDB.
    """
    token: str | None = request.cookies.get(_COOKIE_NAME)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication cookie is missing.",
        )

    user_id = verify_token(token)

    from bson import ObjectId

    user_doc = await users_collection.find_one({"_id": ObjectId(user_id)})
    if user_doc is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found.",
        )

    return UserInDB(
        id=str(user_doc["_id"]),
        email=user_doc["email"],
        username=user_doc["username"],
        created_at=user_doc["created_at"],
    )
