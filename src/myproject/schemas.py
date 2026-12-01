from typing import Annotated

from pydantic import BaseModel, EmailStr, StringConstraints


class StatusResponse(BaseModel):
    status: str


class emailResponse(BaseModel):
    email: str


class UserCreate(BaseModel):
    login: Annotated[str, StringConstraints(min_length=1)]
    name: Annotated[str, StringConstraints(min_length=1)]
    email: EmailStr
    password: Annotated[str, StringConstraints(min_length=6, max_length=32)]


class UserResponse(BaseModel):
    name: str
    email: str


class PetCreate(BaseModel):
    name: str


class petResponse(BaseModel):
    id: int
    name: str


class UserRole(str):
    ADMIN = "admin"
    USER = "user"


class ArticleCreate(BaseModel):
    title: str
    content: str


class ArticleResponse(BaseModel):
    id: int
    title: str
    content: str
