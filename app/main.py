from fastapi import FastAPI
from app.auth.router import router as auth_router
from app.auth.signin import router as signin_router
from app.users.router import router as users_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(signin_router)
app.include_router(users_router)
