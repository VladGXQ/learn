from collections import UserString

from fastapi import APIRouter, status
from myproject.schemas import (
    StatusResponse,
    User,
    UserResponse,
    emailResponse,
    PetCreate,
    petResponse,
)
from fastapi.exceptions import HTTPException
from starlette.status import HTTP_201_CREATED, HTTP_409_CONFLICT

router = APIRouter()
users_database = dict[str, User]()
pets_database: dict[int, petResponse] = {}
next_pet_id = 1


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")


@router.get("/email")
def get_email() -> emailResponse:
    return emailResponse(email="123@gmail.com")


@router.post(
    "/signup",
    status_code=HTTP_201_CREATED,
)
def signup(user: User):
    global users_database
    if user.login in users_database:
        raise HTTPException(HTTP_409_CONFLICT)
    users_database[user.login] = user


@router.get("/users/{login}")
def get_user(login: str) -> UserResponse:
    if login not in users_database:
        raise HTTPException(status.HTTP_404_NOT_FOUND)
    user = users_database[login]
    return UserResponse(name=user.name, email=user.email)


# Создание животного
@router.post("/pets", status_code=201)
def create_pet(pet: PetCreate) -> int:
    global next_pet_id

    pet_id = next_pet_id
    next_pet_id += 1

    pets_database[pet_id] = petResponse(id=pet_id, name=pet.name)

    return pet_id


# Получение животного по ID
@router.get("/pets/{pet_id}")
def get_pet(pet_id: int) -> petResponse:
    if pet_id not in pets_database:
        raise HTTPException(status_code=404, detail="Животное не найдено")

    return pets_database[pet_id]


# Получение всех животных
@router.get("/pets")
def get_all_pets() -> list[petResponse]:
    return list(pets_database.values())
