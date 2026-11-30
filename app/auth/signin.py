from datetime import datetime, timedelta
import os
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, Field

router = APIRouter(prefix="/auth", tags=["auth"])

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Environment configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
if not JWT_SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY environment variable not set")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_SECONDS = int(os.getenv("ACCESS_TOKEN_EXPIRE_SECONDS", "3600"))

# Expected user credentials (for demo purposes only)
EXPECTED_EMAIL = os.getenv("AUTH_USER_EMAIL")
EXPECTED_PASSWORD_HASH = os.getenv("AUTH_USER_PASSWORD_HASH")
if not EXPECTED_EMAIL or not EXPECTED_PASSWORD_HASH:
    raise RuntimeError("AUTH_USER_EMAIL and AUTH_USER_PASSWORD_HASH environment variables must be set")


class TokenResponse(BaseModel):
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field("Bearer", description="Token type")
    expires_in: int = Field(..., description="Seconds until token expiration")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(seconds=ACCESS_TOKEN_EXPIRE_SECONDS))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return encoded_jwt


@router.post("/signin", response_model=TokenResponse)
def signin(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    """Validate user credentials and return a JWT token.

    The endpoint expects form data with `username` (email) and `password` fields,
    matching the OAuth2 password flow. It compares the provided credentials
    against the expected values defined via environment variables.
    """
    email = form_data.username
    password = form_data.password

    if email != EXPECTED_EMAIL or not verify_password(password, EXPECTED_PASSWORD_HASH):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": email})
    return TokenResponse(access_token=access_token, expires_in=ACCESS_TOKEN_EXPIRE_SECONDS)
