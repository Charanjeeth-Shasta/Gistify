from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.database import users_collection
from app.dependencies import get_current_user
from app.models.user import UserCreate, UserInDB, UserLogin, UserResponse
from app.utils.hashing import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

_COOKIE_NAME = "gistify_token"
_COOKIE_MAX_AGE = 3 * 24 * 3600  # 3 days in seconds


def _set_auth_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=_COOKIE_NAME,
        value=token,
        httponly=True,
        secure=True,
        samesite="strict",
        max_age=_COOKIE_MAX_AGE,
    )


@router.post("/signup", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def signup(payload: UserCreate, response: Response) -> UserResponse:
    """Register a new user and return a JWT httpOnly cookie."""

    # Check email uniqueness
    if await users_collection.find_one({"email": payload.email}):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An account with this email already exists.",
        )

    # Check username uniqueness
    if await users_collection.find_one({"username": payload.username}):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This username is already taken.",
        )

    hashed = hash_password(payload.password)
    now = datetime.now(timezone.utc)

    result = await users_collection.insert_one(
        {
            "email": payload.email,
            "username": payload.username,
            "password": hashed,
            "created_at": now,
        }
    )

    user_id = str(result.inserted_id)
    token = create_access_token(user_id)
    _set_auth_cookie(response, token)

    return UserResponse(id=user_id, email=payload.email, username=payload.username)


@router.post("/login", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def login(payload: UserLogin, response: Response) -> UserResponse:
    """Authenticate an existing user and refresh the JWT cookie."""

    user_doc = await users_collection.find_one({"email": payload.email})
    if user_doc is None or not verify_password(payload.password, user_doc["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    user_id = str(user_doc["_id"])
    token = create_access_token(user_id)
    _set_auth_cookie(response, token)

    return UserResponse(
        id=user_id,
        email=user_doc["email"],
        username=user_doc["username"],
    )


@router.post("/logout", status_code=status.HTTP_200_OK)
async def logout(
    response: Response,
    current_user: UserInDB = Depends(get_current_user),
) -> dict:
    """Clear the authentication cookie."""
    response.delete_cookie(key=_COOKIE_NAME, httponly=True, secure=True, samesite="strict")
    return {"message": "Successfully logged out."}
