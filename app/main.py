import os
from fastapi import FastAPI
from app.routers import auth
from app.routers import signin
from app.database import init_db
from app.models.user import User

app = FastAPI()

# Initialize database and create tables
init_db()

# Include API routers
app.include_router(auth.router)
app.include_router(signin.router)
