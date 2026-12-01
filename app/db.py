from sqlmodel import SQLModel, create_engine

# SQLite database file stored locally. Adjust the URL as needed for other DB backends.
engine = create_engine("sqlite:///./test.db", echo=False)

def create_db_and_tables() -> None:
    """Create database tables based on SQLModel models."""
    SQLModel.metadata.create_all(engine)
