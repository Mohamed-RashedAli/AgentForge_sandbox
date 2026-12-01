from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr
from sqlmodel import Session, select
from ..models import User
from ..database import get_session
from passlib.context import CryptContext

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class SignUpRequest(BaseModel):
    email: EmailStr
    username: str
    password: str

class MessageResponse(BaseModel):
    message: str

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

@router.post("/signup", response_model=MessageResponse, status_code=status.HTTP_201_CREATED)
def signup(request: SignUpRequest, session: Session = Depends(get_session)):
    # Check if email or username already exists
    statement = select(User).where((User.email == request.email) | (User.username == request.username))
    result = session.exec(statement).first()
    if result:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email or username already registered")
    user = User(
        email=request.email,
        username=request.username,
        hashed_password=get_password_hash(request.password)
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return {"message": "User created successfully"}
