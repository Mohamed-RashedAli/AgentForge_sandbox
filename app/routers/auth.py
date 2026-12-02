from fastapi import APIRouter, HTTPException, status
from datetime import datetime
import os
import hashlib
from .. import models, schemas

router = APIRouter(prefix="/signup", tags=["auth"])

def hash_password(password: str) -> str:
    secret = os.getenv("PASSWORD_SECRET", "default_secret")
    return hashlib.sha256(f"{password}{secret}".encode()).hexdigest()

@router.post("", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def signup(request: schemas.SignUpRequest):
    if request.password != request.passwordConfirmation:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    if models.get_user_by_email(request.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = hash_password(request.password)
    user = models.create_user(email=request.email, password_hash=hashed)
    return schemas.UserResponse(id=user.id, email=user.email, createdAt=user.created_at.isoformat())
