# app/schemas/todo.py
from pydantic import BaseModel
from typing import Optional
from pydantic import ConfigDict

# What client sends when creating a new todo
class TodoCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: str
    description: Optional[str] = None

# What client receives when reading a todo
class TodoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: Optional[str] = None
    completed: bool
    owner_id: int

# Schema for updating a todo (fields optional)
class TodoUpdate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
