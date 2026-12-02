import os
from sqlmodel import SQLModel, create_engine, Session
from typing import Generator

# Database URL can be overridden via the DATABASE_URL environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./sqlite.db")
engine = create_engine(DATABASE_URL, echo=False)

def init_db() -> None:
    """Create database tables if they do not exist."""
    from app.models import User
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    """FastAPI dependency that provides a database session."""
    with Session(engine) as session:
        yield session
