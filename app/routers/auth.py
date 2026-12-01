from fastapi import APIRouter, HTTPException, status, Body
from pydantic import BaseModel, Field
from typing import Annotated
import os
from datetime import datetime, timedelta
from jose import jwt

router = APIRouter(prefix="/auth", tags=["auth"])


class SignInRequest(BaseModel):
    identifier: str = Field(..., description="Email or username")
    password: str = Field(..., description="Password")


class TokenResponse(BaseModel):
    token: str


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    secret_key = os.getenv("JWT_SECRET_KEY", "secret")
    algorithm = os.getenv("JWT_ALGORITHM", "HS256")
    return jwt.encode(to_encode, secret_key, algorithm=algorithm)


@router.post("/signin", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def signin(payload: SignInRequest = Body(...)):
    expected_identifier = os.getenv("AUTH_IDENTIFIER")
    expected_password = os.getenv("AUTH_PASSWORD")
    if not expected_identifier or not expected_password:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Auth credentials not configured",
        )
    if payload.identifier != expected_identifier or payload.password != expected_password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    access_token = create_access_token({"sub": payload.identifier})
    return TokenResponse(token=access_token)
