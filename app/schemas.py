from pydantic import BaseModel, EmailStr, Field

class SignUpRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)
    passwordConfirmation: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    createdAt: str
