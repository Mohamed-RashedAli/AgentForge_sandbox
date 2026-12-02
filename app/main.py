from fastapi import FastAPI
from .routers import auth, signin

app = FastAPI()
app.include_router(auth.router)
app.include_router(signin.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
