from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

DB_URL = "sqlite+aiosqlite:///myproject.db"
engine = create_async_engine(DB_URL)
ssession = async_sessionmaker(engine, expire_on_commit=False)


class Base(AsyncAttrs, DeclarativeBase): ...


async def init_db():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
