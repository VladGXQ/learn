from contextlib import asynccontextmanager

from fastapi import FastAPI

from myproject.db import engine, init_db, ssession
from myproject.repositories import PetsRepository, UserRepository
from myproject.router import router
from myproject.services import ArticleService, PetService, UserService


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Инициализация сервисов и репозиториев
    await init_db()
    yield
    ## Очистка ресурсов при завершении приложения
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
app.state.async_session_maker = ssession
user_repository = UserRepository()
app.state.user_service = UserService(user_repository)
app.state.article_service = ArticleService(user_repository)
pets_repository = PetsRepository()
app.state.pets_service = PetService(user_repository, pets_repository)
app.include_router(router)
