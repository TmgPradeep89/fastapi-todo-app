# app/schemas/user.py
from pydantic import BaseModel, EmailStr
from pydantic import ConfigDict

# Schema used when creating a new user (registration)
class UserCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    username: str
    email: EmailStr
    password: str

# Schema used when returning user info (no password)
class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    email: EmailStr
