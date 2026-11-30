from pydantic import BaseModel, EmailStr

class UserSignup(BaseModel):
    email: EmailStr
    password: str
    name: str
    profile_picture: str

class AuthToken(BaseModel):
    access_token: str
    token_type: str
    expires_in: int
