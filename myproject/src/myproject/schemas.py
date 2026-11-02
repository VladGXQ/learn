from pydantic import BaseModel


class StatusResponse(BaseModel):
    status: str


class emailResponse(BaseModel):
    email: str


class User(BaseModel):
    login: str
    name: str
    email: str
    password: str


class UserResponse(BaseModel):
    name: str
    email: str


class PetCreate(BaseModel):
    name: str


class petResponse(BaseModel):
    id: int
    name: str
