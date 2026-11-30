from fastapi import HTTPException
from starlette import status

from myproject.models import User, Pet
from myproject.repositories import PetsRepository, UserRepository
from myproject.schemas import PetCreate, UserCreate, UserRole, petResponse
from sqlalchemy.ext.asyncio import AsyncSession


class UserService:
    def __init__(self, user_repository: UserRepository):
        self.__user_repository = user_repository

    async def signup(self, user: UserCreate, session: AsyncSession) -> User:
        all_users = await self.__user_repository.get_all(session)

        l_em = await self.__user_repository.check_vse(user.login, user.email)
        if not l_em:
            raise HTTPException(
                status.HTTP_409_CONFLICT, detail="Такой логин или email уже существует"
            )

        if len(all_users) == 0:
            role = UserRole.ADMIN
        else:
            role = UserRole.USER
        model = User(
            # id=0,
            login=user.login,
            name=user.name,
            role=role,
            email=user.email,
            password=user.password,
        )
        await self.__user_repository.save(model, session)

        return model

    async def get_by_id(self, id: int, session: AsyncSession) -> User:
        model = await self.__user_repository.get_by_id(id, session)
        if model is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
        return model

    async def get_all(self, session: AsyncSession) -> list[User]:
        return await self.__user_repository.get_all(session)


class PetService:
    def __init__(self, pets_repository: PetsRepository):
        self.__pets_repository = pets_repository

    async def create_pet(self, pet: PetCreate, session: AsyncSession) -> petResponse:
        model = Pet(name=pet.name)
        await self.__pets_repository.save(model, session)
        return petResponse(id=model.id, name=model.name)

    async def get_pet_by_id(self, pet_id: int, session: AsyncSession) -> petResponse:
        model = await self.__pets_repository.get_by_id(pet_id, session)

        if model is None:
            raise HTTPException(status_code=404)

        return petResponse(id=model.id, name=model.name)

    async def get_all_pets(self, session: AsyncSession) -> list[petResponse]:
        pets = await self.__pets_repository.get_all(session)
        return [petResponse(id=pet.id, name=pet.name) for pet in pets]

    async def get_pets_by_name(
        self, name: str, session: AsyncSession
    ) -> list[petResponse]:
        pets = await self.__pets_repository.get_by_name(name, session)
        return [petResponse(id=pet.id, name=pet.name) for pet in pets]
