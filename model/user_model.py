from pydantic import BaseModel 
from datetime import datetime


class UserBase(BaseModel):
    email: str
    username: str
    role: str
    is_active: bool

class UserCreate(UserBase):
    password: str

class UserUpdate(BaseModel):
    email: str | None = None
    username: str | None = None
    role: str | None = None
    is_active: bool | None = None

class User(UserBase):
    id: str
    created_at: datetime


