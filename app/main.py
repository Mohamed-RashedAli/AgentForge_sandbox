from fastapi import FastAPI
from .database import create_db_and_tables
from .routers import auth
from .middleware.auth import JWTAuthMiddleware

app = FastAPI()
app.add_middleware(JWTAuthMiddleware)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(auth.router)
