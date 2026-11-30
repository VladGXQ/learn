from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from myproject.models import User, Pet
from myproject.schemas import petResponse


class UserRepository:
    def __init__(self): ...

    async def save(self, user: User, session: AsyncSession):
        session.add(user)
        await session.commit()

    async def get_by_id(self, id: int, session: AsyncSession) -> User | None:
        return await session.get(User, id)

    async def get_all(self, session: AsyncSession) -> list[User]:
        q = select(User).order_by
        s = await session.execute(q)
        return list(s.scalars().all())

    async def check_vse(self, login: str, email: str) -> bool:
        for existing_user in self.__table.values():
            if existing_user.login == login or existing_user.email == email:
                return False
        return True


class PetsRepository:
    def __init__(self): ...

    async def save(self, pet: Pet, session: AsyncSession):
        session.add(pet)
        await session.commit()
        await session.refresh(pet)

    async def get_by_id(self, id: int, session: AsyncSession) -> Pet | None:
        return await session.get(Pet, id)

    async def get_all(self, session: AsyncSession) -> list[Pet]:
        q = select(Pet).order_by(Pet.id)
        s = await session.execute(q)
        return list(s.scalars().all())

    async def get_by_name(self, name: str, session: AsyncSession) -> list[Pet]:
        q = select(Pet).where(Pet.name == name)
        s = await session.execute(q)
        return list(s.scalars().all())
