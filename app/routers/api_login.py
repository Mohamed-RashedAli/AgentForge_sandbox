from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import os
import bcrypt
import jwt

router = APIRouter(prefix="/api", tags=["auth"])

class LoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login(request: LoginRequest):
    if not request.username or not request.password:
        raise HTTPException(status_code=400, detail="Invalid credentials")
    secret = os.getenv("JWT_SECRET")
    if not secret:
        raise HTTPException(status_code=500, detail="Server misconfiguration")
    stored_hash = os.getenv("USER_PASSWORD_HASH")
    if not stored_hash:
        raise HTTPException(status_code=500, detail="Server misconfiguration")
    if not bcrypt.checkpw(request.password.encode(), stored_hash.encode()):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = jwt.encode({"sub": request.username}, secret, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}
