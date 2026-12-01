from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, Field, validator
import os
import jwt
import hashlib

router = APIRouter(prefix="/auth", tags=["auth"])

# Simple in‑memory user store
_user_db: dict[str, dict] = {}

class SignUpRequest(BaseModel):
    username: str = Field(..., min_length=3)
    email: EmailStr
    password: str = Field(..., min_length=6)
    passwordConfirmation: str

    @validator("passwordConfirmation")
    def passwords_match(cls, v, values):
        if "password" in values and v != values["password"]:
            raise ValueError("passwords do not match")
        return v

class TokenResponse(BaseModel):
    token: str

@router.post("/signup", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
def signup(data: SignUpRequest):
    if data.username in _user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")
    # Hash password (simple SHA‑256 for demonstration; replace with a stronger algorithm in production)
    pwd_hash = hashlib.sha256(data.password.encode()).hexdigest()
    _user_db[data.username] = {"email": data.email, "password_hash": pwd_hash}
    secret = os.getenv("JWT_SECRET")
    if not secret:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="JWT secret not configured")
    token = jwt.encode({"sub": data.username}, secret, algorithm="HS256")
    return {"token": token}
