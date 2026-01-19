from fastapi import APIRouter
from controller import auth_controller
from controller.auth_controller import login_route

router = APIRouter()

@router.post("/login")
async def login_route(data: dict):
    return await auth_controller.login_route(data)