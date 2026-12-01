from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
import os
import jwt
from datetime import datetime, timedelta

router = APIRouter(prefix="/auth", tags=["auth"])

class SignInRequest(BaseModel):
    emailOrUsername: str = Field(..., description="User email or username")
    password: str = Field(..., description="User password")

class SignInResponse(BaseModel):
    token: str

def get_jwt_secret() -> str:
    secret = os.getenv("JWT_SECRET_KEY")
    if not secret:
        raise RuntimeError("JWT_SECRET_KEY not set")
    return secret

# Dummy user for demonstration; replace with real user store in production
DUMMY_USER = {
    "email": os.getenv("DUMMY_USER_EMAIL", "user@example.com"),
    "username": os.getenv("DUMMY_USER_USERNAME", "testuser"),
    "password": os.getenv("DUMMY_USER_PASSWORD", "secret123"),  # plain for demo only
}

def verify_credentials(email_or_username: str, password: str) -> bool:
    return (
        (email_or_username == DUMMY_USER["email"] or email_or_username == DUMMY_USER["username"])
        and password == DUMMY_USER["password"]
    )

@router.post("/signin", response_model=SignInResponse)
def signin(request: SignInRequest) -> SignInResponse:
    if not verify_credentials(request.emailOrUsername, request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    secret = get_jwt_secret()
    payload = {
        "sub": request.emailOrUsername,
        "exp": datetime.utcnow() + timedelta(hours=1),
        "iat": datetime.utcnow(),
    }
    token = jwt.encode(payload, secret, algorithm="HS256")
    return SignInResponse(token=token)
