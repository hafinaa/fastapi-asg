import os
from dotenv import load_dotenv
from sqlmodel import SQLModel, create_engine, Session, Field
from typing import Optional
from app.schema import Priority

load_dotenv(override=True)

engine = create_engine(
    os.environ.get("DATABASE_URL", "sqlite:///./data/dev.db"), echo=True
)


def get_db_session():
    with Session(engine) as session:
        yield session


class Todo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(None, min_length=5, max_length=100, description="Todo name")
    description: Optional[str] = Field(default="", description="Desc of todo")
    priority: Optional[int] = Field(default=Priority.LOW)
