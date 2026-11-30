import os
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

router = APIRouter()

class LoginRequest(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)

@router.post("/login")
def login(request: LoginRequest):
    expected_user = os.getenv("APP_USERNAME")
    expected_pass = os.getenv("APP_PASSWORD")
    if expected_user is None or expected_pass is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Authentication configuration not set",
        )
    if request.username == expected_user and request.password == expected_pass:
        return {"access_token": "dummy-token"}
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid credentials",
    )
