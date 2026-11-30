from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
import os
import base64

router = APIRouter()

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)

@router.post("/login")
def login(data: LoginRequest):
    expected_user = os.getenv("APP_USERNAME")
    expected_pass = os.getenv("APP_PASSWORD")
    if not (expected_user and expected_pass):
        raise HTTPException(status_code=500, detail="Server not configured")
    if data.username != expected_user or data.password != expected_pass:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    secret = os.getenv("APP_SECRET_KEY", "default_secret")
    token_bytes = f"{data.username}:{secret}".encode()
    token = base64.urlsafe_b64encode(token_bytes).decode()
    return {"access_token": token, "token_type": "bearer"}
