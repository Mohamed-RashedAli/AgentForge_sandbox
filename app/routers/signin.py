from typing import Annotated
from datetime import timedelta

from fastapi import APIRouter, HTTPException, status, Depends
from fastapi import Body
from sqlmodel import Session, select

from ..models import User
from ..utils import verify_password, create_access_token
from ..database import engine

router = APIRouter(prefix="/signin", tags=["auth"])

class SignInRequest(BaseModel):
    emailOrUsername: str
    password: str

class TokenResponse(BaseModel):
    token: str

def get_session() -> Session:
    with Session(engine) as session:
        yield session

@router.post("/", response_model=TokenResponse)
def sign_in(
    payload: SignInRequest = Body(...),
    session: Session = Depends(get_session),
):
    stmt = select(User).where(
        (User.email == payload.emailOrUsername) | (User.username == payload.emailOrUsername)
    )
    user = session.exec(stmt).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    access_token = create_access_token(data={"sub": str(user.id)}, expires_delta=timedelta(minutes=30))
    return TokenResponse(token=access_token)
