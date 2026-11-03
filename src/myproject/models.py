from pydantic import BaseModel


class User(BaseModel):
    id: int
    login: str
    name: str
    email: str
    password: str
