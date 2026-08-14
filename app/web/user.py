from fastapi import APIRouter, Request, Response, Depends, Form
from fastapi.responses import RedirectResponse
from app.templates import template
from app.services.user import register, login
from app.db.dependencies import get_db, AsyncSession
from app.core.JWT import create_access_token
from app.schemas.user import UserRegister, UserLogin

router = APIRouter(prefix="/user")

@router.get("/register")
async def regiter_user(request: Request):
    return template.TemplateResponse(request, "user/register.html")

@router.post("/register")
async def register_user_post(response: Response, data: UserRegister = Form(...), db: AsyncSession = Depends(get_db)):
    reg = await register(data.username, data.email, data.phone, data.password, db)

    if isinstance(reg, str):
        return {"error": reg}

    token = create_access_token(reg.id)

    response = RedirectResponse("/", status_code=303)
    response.set_cookie(key="access_token", value=token, max_age=1800, httponly=True, secure=False, samesite="lax")

    return response


@router.get("/login")
async def login_user(request: Request):
    return template.TemplateResponse(request, "user/login.html")

@router.post("/login")
async def login_user_post(response: Response, data: UserLogin = Form(...), db: AsyncSession = Depends(get_db)):
    log = await login(data.email, data.password, db)

    if isinstance(log, str):
        return {"error": log}

    token = create_access_token(log.id)

    response = RedirectResponse("/", status_code=303)
    response.set_cookie(key="access_token", value=token, max_age=1800, httponly=True, secure=False, samesite="lax")

    return response

@router.get("/logout")
async def logout_user(respones: Response):
    response = RedirectResponse("/", status_code=303)
    response.delete_cookie(key="access_token")

    return response