from datetime import datetime, timedelta
import os
from typing import Annotated

import jwt
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, Field

router = APIRouter(prefix="", tags=["auth"])


class SignInRequest(BaseModel):
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=1, description="User password")


class AuthResponse(BaseModel):
    token: str = Field(..., description="JWT access token")
    expiresIn: int = Field(..., description="Expiration time in seconds")


def _verify_credentials(email: str, password: str) -> bool:
    """Very simple credential check.

    In a real application this would query a user store and verify a hashed
    password. Here we compare against environment variables for demonstration.
    """
    expected_email = os.getenv("AUTH_USER_EMAIL")
    expected_password = os.getenv("AUTH_USER_PASSWORD")
    return email == expected_email and password == expected_password


@router.post("/signin", response_model=AuthResponse)
def sign_in(request: SignInRequest) -> AuthResponse:
    if not _verify_credentials(request.email, request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    secret_key = os.getenv("JWT_SECRET", "defaultsecret")
    expires_in = int(os.getenv("JWT_EXPIRES_IN", "3600"))
    expire = datetime.utcnow() + timedelta(seconds=expires_in)
    payload = {"sub": request.email, "exp": expire}
    token = jwt.encode(payload, secret_key, algorithm="HS256")
    return AuthResponse(token=token, expiresIn=expires_in)
