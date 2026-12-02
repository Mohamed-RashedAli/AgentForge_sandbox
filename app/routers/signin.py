from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr
from app.services.auth import authenticate_user, create_access_token

router = APIRouter(prefix="/signin", tags=["auth"])


class SignInRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str


@router.post("/", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def signin(request: SignInRequest):
    user = authenticate_user(request.email, request.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )
    access_token = create_access_token({"sub": user["email"]})
    return {"access_token": access_token}
