from fastapi import APIRouter, HTTPException, status
from .schemas import UserSignup, AuthToken
from .utils import get_password_hash, create_access_token, ACCESS_TOKEN_EXPIRE_SECONDS

router = APIRouter(prefix="/auth", tags=["auth"])

# Simple in‑memory user store
users_db: dict[str, dict] = {}

@router.post("/signup", response_model=AuthToken)
def signup(user: UserSignup):
    if user.email in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    hashed_password = get_password_hash(user.password)
    users_db[user.email] = {
        "email": user.email,
        "name": user.name,
        "profile_picture": user.profile_picture,
        "hashed_password": hashed_password,
    }
    access_token = create_access_token(data={"sub": user.email})
    return AuthToken(
        access_token=access_token,
        token_type="Bearer",
        expires_in=ACCESS_TOKEN_EXPIRE_SECONDS,
    )
