from pydantic import BaseModel, EmailStr
from datetime import datetime
from app.models.user import RoleEnum
from typing import Optional


class UserCreate(BaseModel):
    nom: str
    prenom: str
    email: EmailStr
    password: str
    role: RoleEnum = RoleEnum.client


class UserUpdate(BaseModel):
    nom: Optional[str] = None
    prenom: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None


class UserOut(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    role: RoleEnum
    created_at: datetime

    model_config = {"from_attributes": True}