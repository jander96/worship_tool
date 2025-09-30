from datetime import datetime

from pydantic import BaseModel, Field

from app.data.models import UserRole

class UserBase(BaseModel):
    name: str | None = Field(default=None)
    role: UserRole | None = Field(default=UserRole.GENERAL_SUPPORT)


class UserCreate(UserBase):
    username:str = Field(...)
    password:str = Field(...)

class UserUpdate(UserBase):
    username:str|None = None
    password:str|None = None
    is_active:bool|None = None

class UserRead(BaseModel):
    id: int
    username: str
    name: str| None = None
    role: UserRole | None = Field(default=UserRole.GENERAL_SUPPORT)
    is_active: bool
    created_at: datetime
    updated_at: datetime
