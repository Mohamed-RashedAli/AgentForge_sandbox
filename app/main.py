import os
from fastapi import FastAPI
from app.routers import auth
from app.database import init_db

app = FastAPI()

# Initialize database and create tables
init_db()

# Include API routers
app.include_router(auth.router)
