from fastapi import FastAPI
from .routers import auth, signin
from .db import engine, create_db_and_tables

app = FastAPI()
app.include_router(auth.router)
app.include_router(signin.router)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
