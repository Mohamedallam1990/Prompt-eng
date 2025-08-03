from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
import uuid


class UserBase(BaseModel):
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    is_active: Optional[bool] = True
    role: Optional[str] = "user"  # user, admin, etc.


class UserCreate(UserBase):
    email: EmailStr
    password: str
    full_name: str


class UserUpdate(UserBase):
    password: Optional[str] = None


class UserInDBBase(UserBase):
    id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class UserResponse(UserInDBBase):
    pass


class TeamBase(BaseModel):
    name: str
    description: Optional[str] = None


class TeamCreate(TeamBase):
    pass


class TeamUpdate(TeamBase):
    name: Optional[str] = None


class TeamInDBBase(TeamBase):
    id: str
    owner_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        orm_mode = True


class TeamWithMembers(TeamInDBBase):
    members: List[UserResponse] = []


class TeamResponse(TeamInDBBase):
    pass