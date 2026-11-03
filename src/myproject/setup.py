from fastapi import FastAPI
from myproject.repositories import UserRepository, PetsRepository
from myproject.router import router, users_database
from myproject.services import UserService, PetService


app = FastAPI()
user_repository = UserRepository()
app.state.user_service = UserService(user_repository)
pets_repository = PetsRepository()
app.state.pets_service = PetService(pets_repository)
app.include_router(router)
