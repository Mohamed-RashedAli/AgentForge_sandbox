from fastapi import FastAPI
from .database import init_db
from .routers import auth, signin
from . import models

app = FastAPI()

app.include_router(auth.router)
app.include_router(signin.router)

@app.on_event("startup")
def on_startup():
    init_db()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
