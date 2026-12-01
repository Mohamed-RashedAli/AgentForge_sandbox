from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from passlib.context import CryptContext
from sqlmodel import select

from app.database import get_session
from app.models import User

router = APIRouter(prefix="", tags=["auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class SignupRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)

@router.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(request: SignupRequest):
    with get_session() as session:
        # Check if user already exists
        existing_user = session.exec(select(User).where(User.email == request.email)).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
        # Hash password
        hashed_password = pwd_context.hash(request.password)
        # Create user
        user = User(email=request.email, hashed_password=hashed_password)
        session.add(user)
        session.commit()
        session.refresh(user)
    return {"message": "User created successfully"}
