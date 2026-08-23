from fastapi import APIRouter, Request, Response, Depends, Form
from fastapi.responses import RedirectResponse
from app.templates import template
from app.services.user import register, login, edit
from app.db.dependencies import get_db, AsyncSession
from app.core.JWT import create_access_token, get_current_user
from app.schemas.user import UserRegister, UserLogin
from .language_user import get_browser_language

router = APIRouter(prefix="/user")

@router.get("/register")
async def regiter_user(request: Request):
    language = get_browser_language(request)
    print(f"_____________________________________________\n {language}")
    if language == "uk":
        tel = "Телефон"
        pasw = "Пароль"
        lang = "Мова"
        reg = "Реєструватися"
    elif language == "de":
        tel = "Telefon"
        pasw = "Passwort"
        lang = "Sprache"
        reg = "Registrieren"
    else:
        tel = "Phone"
        pasw = "Password"
        lang = "Language"
        reg = "Register"
    return template.TemplateResponse(request, "user/register.html", context={"tel": tel, "pasw": pasw, "lang": lang, "reg": reg})

@router.post("/register")
async def register_user_post(response: Response, data: UserRegister = Form(...), db: AsyncSession = Depends(get_db)):
    reg = await register(data.username, data.email, data.phone, data.language, data.password, db)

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


@router.get("/profil")
async def profil_user(request: Request, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        return RedirectResponse("/user/login", status_code=303)

    user = await get_current_user(token, db)
    return template.TemplateResponse(request, name="user/profil.html", context={"user": user})


@router.get("/profil/edit")
async def edit_profil(request: Request, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")
    if not token:
        return RedirectResponse("/user/login", status_code=303)

    user = await get_current_user(token, db)
    return template.TemplateResponse(request, name="user/edit_profil.html", context={"user": user})

@router.post("/profil/edit")
async def edit_profil_post(request: Request, username: str | None = Form(None), language: str = Form(...), db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")

    user = await get_current_user(token, db)
    profil_edit = await edit(user.id, username, language, db)

    return RedirectResponse("/user/profil/edit", status_code=303)