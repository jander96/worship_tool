from fastapi import APIRouter
from fastapi.params import Depends

from app.data.services.user_service import get_user_service, UserService
from app.presenter.schemes.user import UserCreate, UserRead, UserUpdate
from fastapi_pagination import Page

user_router = APIRouter(prefix="/users", tags=["users"])

@user_router.post('/', response_model=UserRead)
async def create_user(user: UserCreate, service: UserService =  Depends(get_user_service)):
    return service.add_user(user)

@user_router.get('/', response_model=Page[UserRead])
async def get_users(service: UserService =  Depends(get_user_service)):
    return service.get_users()

@user_router.get('/{user_id}', response_model=UserRead)
async def get_user(user_id: int,service: UserService = Depends(get_user_service)):
    return service.get_user(user_id)

@user_router.put('/{user_id}', response_model=UserRead)
async def update_user(user_id: int,user: UserUpdate,service: UserService = Depends(get_user_service)):
    return service.update_user(user_id, user)

@user_router.delete('/{user_id}')
async def delete_user(user_id: int, service: UserService = Depends(get_user_service)):
    return service.delete_user(user_id)
