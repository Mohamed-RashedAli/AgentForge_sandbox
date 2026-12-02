from fastapi import FastAPI
from .auth import router as auth_router
from .db import init_db

app = FastAPI()
init_db()
app.include_router(auth_router)
