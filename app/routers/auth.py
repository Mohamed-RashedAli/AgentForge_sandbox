import os
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlmodel import Session, select
from app.database import get_session
from app.models import User
from passlib.context import CryptContext

router = APIRouter()

# Password hashing configuration
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
PEPPER = os.getenv("PASSWORD_PEPPER", "")

class SignUpRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class SignUpResponse(BaseModel):
    message: str

def get_password_hash(password: str) -> str:
    """Hash the password with an optional pepper from environment variables."""
    return pwd_context.hash(password + PEPPER)

@router.post(
    "/signup",
    response_model=SignUpResponse,
    status_code=status.HTTP_201_CREATED,
)
def signup(
    payload: SignUpRequest,
    session: Session = Depends(get_session),
):
    # Check for existing user with the same email
    statement = select(User).where(User.email == payload.email)
    existing_user = session.exec(statement).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    # Create and store the new user
    user = User(
        email=payload.email,
        hashed_password=get_password_hash(payload.password),
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return SignUpResponse(message="User created successfully")
