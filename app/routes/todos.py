from typing import List, Optional
from sqlmodel import Session, select
from fastapi import FastAPI, HTTPException, Depends, APIRouter

from app.schema import TodoCreate, TodoRead
from app.database import get_db_session, Todo

todo_router = APIRouter(prefix="/todos")


@todo_router.get("/{todo_id}")
async def get_todo(todo_id: int, db: Session = Depends(get_db_session)) -> Todo:
    todo = db.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@todo_router.get("/")
async def get_todos(
    first_n: Optional[int] = None, db: Session = Depends(get_db_session)
):
    if first_n:
        todos = db.exec(select(Todo).limit(first_n)).all()
    else:
        todos = db.exec(select(Todo)).all()
    return todos


@todo_router.post("/", status_code=201)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db_session)):
    new_todo = Todo(name=todo.name, description=todo.description)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


# @todo_router.patch("/{todo_id}", status_code=200)
# def update_todo(
#     todo_id: int, update_data: TodoUpdate, db: Session = Depends(get_db_session)
# ):
#     db_todo = db.get(Todo, todo_id)
#     if not db_todo:
#         raise HTTPException(status_code=404, detail="Todo not found")
#     update_dict = update_data.model_dump(exclude_unset=True)
#     for key, value in update_dict.items():
#         setattr(db_todo, key, value)
#     db.add(db_todo)
#     db.commit()
#     db.refresh(db_todo)
#     return db_todo


@todo_router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db_session)):
    todo = db.get(Todo, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return todo
