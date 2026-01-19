from fastapi import APIRouter

from controller import user_controller
from model.user_model import UserCreate, UserUpdate

router = APIRouter()

@router.get("/", status_code= 200)
async def get_users():
    return await user_controller.get_users()

@router.get("/{id_user}", status_code=200)
async def get_user_by_id(id_user:str):
    return await user_controller.get_user_by_id(id_user)

@router.post("/", status_code=201)
async def create_user(user:UserCreate):
    return await user_controller.create_user(user)

@router.delete("/{id_user}",status_code=200)
async def delete_user_by_id(id_user:str):
    return await user_controller.delete_user_by_id(id_user)

@router.put("/{id_user}",status_code=200)
async def update_user(id_user:str, user:UserUpdate):
    return await user_controller.update_user(id_user,user)