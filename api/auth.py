import os
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from passlib.context import CryptContext

router = APIRouter(prefix="/api", tags=["auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)

@router.post("/login")
def login(request: LoginRequest):
    expected_user = os.getenv("ADMIN_USERNAME")
    expected_hash = os.getenv("ADMIN_PASSWORD_HASH")
    if not expected_user or not expected_hash:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Authentication configuration not set",
        )
    if request.username != expected_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    if not pwd_context.verify(request.password, expected_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"message": "Login successful"}
