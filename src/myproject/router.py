from typing import Annotated

from fastapi import APIRouter, Depends, Request, status
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from starlette.status import HTTP_201_CREATED, HTTP_409_CONFLICT

from myproject.models import User
from myproject.schemas import (
    PetCreate,
    StatusResponse,
    UserCreate,
    UserResponse,
    emailResponse,
    petResponse,
)
from myproject.services import PetService, UserService

router = APIRouter()
users_database = dict[str, User]()


def get_user_service(request: Request) -> UserService:
    return request.app.state.user_service


def get_pet_service(request: Request) -> PetService:
    return request.app.state.pets_service


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
PetServiceDep = Annotated[PetService, Depends(get_pet_service)]


async def get_session(request: Request) -> AsyncSession:
    async_session_maker: async_sessionmaker[AsyncSession] = (
        request.app.state.async_session_maker
    )
    async with async_session_maker() as sess:
        yield sess


SessionDep = Annotated[AsyncSession, Depends(get_session)]


@router.get("/status")
def get_status() -> StatusResponse:
    return StatusResponse(status="ok")


@router.get("/email")
def get_email() -> emailResponse:
    return emailResponse(email="123@gmail.com")


def signup_legacy(user: User):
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
async def create_pet(
    pet: PetCreate,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> int:
    create_pet_response = await pet_service.create_pet(pet, session)
    return create_pet_response.id


@router.get("/pets/search")
async def search_pets(
    name: str,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> list[petResponse]:
    return await pet_service.get_pets_by_name(name, session)


# Получение животного по ID
@router.get("/pets/{pet_id}")
async def get_pet(
    pet_id: int,
    pet_service: PetServiceDep,
    session: SessionDep,
) -> petResponse:
    model = await pet_service.get_pet_by_id(pet_id, session)
    return model


# Получение всех животных
@router.get("/pets")
async def get_all_pets(
    pet_service: PetServiceDep,
    session: SessionDep,
) -> list[petResponse]:
    return await pet_service.get_all_pets(session)


@router.post(
    "/signup",
    status_code=HTTP_201_CREATED,
)
async def signup(
    user: UserCreate, user_service: UserServiceDep, session: SessionDep
) -> UserResponse:
    await user_service.signup(user, session)


@router.get("/users/id/{id}")
async def get_user_by_id(id: int, user_service: UserServiceDep) -> UserResponse:
    user = await user_service.get_by_id(id)
    return UserResponse(
        name=user.name,
        email=user.email,
    )


@router.get("/users")
async def get_all_users(user_service: UserServiceDep) -> list[UserResponse]:
    users = await user_service.get_all()
    return [UserResponse(name=user.name, email=user.email) for user in users]
