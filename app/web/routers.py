from fastapi import APIRouter
from .home import router
from .user import router as user_router
from .menu import router as menu_router

web_routers = APIRouter()

web_routers.include_router(router)
web_routers.include_router(user_router)
web_routers.include_router(menu_router)