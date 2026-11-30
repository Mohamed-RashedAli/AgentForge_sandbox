from typing import Optional

from fastapi import APIRouter, Depends, Header, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/users", tags=["users"])

# Simple in‑memory user store for demonstration purposes
_FAKE_DB = {
    "user1": {"name": "John Doe", "profile_picture": None},
    "user2": {"name": "Jane Smith", "profile_picture": None},
}


def get_current_user(x_user_id: str = Header(..., alias="X-User-Id")) -> dict:
    """Retrieve the current user based on a custom header.

    In a real application this would verify a JWT or session token.
    """
    user = _FAKE_DB.get(x_user_id)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid user ID")
    return user


class UpdateUserRequest(BaseModel):
    name: str = Field(..., description="The new name of the user")
    profile_picture: Optional[str] = Field(
        None, description="Optional URL or base64 string for the profile picture"
    )


class UserResponse(BaseModel):
    name: str
    profile_picture: Optional[str] = None


@router.patch("/me", response_model=UserResponse)
def update_me(
    payload: UpdateUserRequest,
    current_user: dict = Depends(get_current_user),
) -> UserResponse:
    """Update the authenticated user's profile.

    The function mutates the in‑memory user record and returns the updated data.
    """
    current_user["name"] = payload.name
    if payload.profile_picture is not None:
        current_user["profile_picture"] = payload.profile_picture
    return UserResponse(name=current_user["name"], profile_picture=current_user.get("profile_picture"))
