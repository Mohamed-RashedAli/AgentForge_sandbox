from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.signup import router as signup_router
from app.db import create_db_and_tables

app = FastAPI()
app.include_router(auth_router)
app.include_router(signup_router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
