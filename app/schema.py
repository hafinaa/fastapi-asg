from enum import IntEnum
from typing import Optional
from sqlmodel import SQLModel, Field
from pydantic import BaseModel


class Priority(IntEnum):
    LOW = 3
    MEDIUM = 2
    HIGH = 1


# class TodoUpdate(SQLModel):
#     name: Optional[str] = None
#     description: Optional[str] = None
#     priority: Optional[Priority] = None


class TodoCreate(BaseModel):
    name: str
    description: str
    priority: Priority


class TodoRead(BaseModel):
    name: str
    description: str
    priority: Priority
