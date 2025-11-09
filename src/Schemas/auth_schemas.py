from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum

class ROLE(str, Enum):
    ADMIN = 'admin'
    USER = 'user'

class TokenData(BaseModel):
    email: Optional[str] = None


class UserRegister(BaseModel):
    name: str = Field(..., min_length=1, max_length=99)
    email: str = Field(..., min_length=1, max_length=99)
    password: str = Field(...,max_length=8)
    role: Optional[str] = Field(default=ROLE.USER)


class UserLogin(BaseModel):
    email: str = Field(..., min_length=1)
    password: str


class UserResponde(BaseModel):
    id: int
    name: str
    email: str
    role: ROLE

    class Config:
        form_attributes: True