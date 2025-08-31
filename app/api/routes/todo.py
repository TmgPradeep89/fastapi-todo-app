from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.tasks.background import send_email

from app.db.session import get_db
from app.models.todo import Todo
from app.schemas.todo import TodoCreate, TodoOut, TodoUpdate
from app.core.security import get_current_user  # should return user with .id and .email

router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/", response_model=TodoOut)
def create_todo(
    todo_in: TodoCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    # Create the todo
    todo = Todo(
        title=todo_in.title,
        description=todo_in.description,
        owner_id=current_user.id,
        completed=False
    )
    db.add(todo)
    db.commit()
    db.refresh(todo)

    # Add a background task
    background_tasks.add_task(
        send_email,
        current_user.email,
        f"Todo '{todo.title}' created successfully!"
    )

    return todo


@router.get("/", response_model=List[TodoOut])
def get_todos(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    todos = db.query(Todo).filter(Todo.owner_id == current_user.id).all()
    return todos


@router.put("/{todo_id}", response_model=TodoOut)
def update_todo(
    todo_id: int,
    todo_in: TodoUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    todo = db.query(Todo).filter(Todo.id == todo_id, Todo.owner_id == current_user.id).first()
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

    for key, value in todo_in.dict(exclude_unset=True).items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)
    return todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    todo = db.query(Todo).filter(Todo.id == todo_id, Todo.owner_id == current_user.id).first()
    if not todo:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

    db.delete(todo)
    db.commit()
