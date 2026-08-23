from fastapi import APIRouter, Request, Response, UploadFile, File, Depends, Form
from fastapi.responses import RedirectResponse
from app.templates import template
from app.services.menu import add_category, add_dish, all_category, get_category_with_dishes, get_one_category_with_dishes, get_one_dish
from app.db.dependencies import get_db, AsyncSession
from app.schemas.menu import DisheSchema
from app.core.JWT import get_current_user
from .language_user import get_browser_language

router = APIRouter()

@router.get("/add_category")
async def add_categories(request: Request):
    #Зробити перевірку користувача, якщо користувач не admin то зайти не можна
    return template.TemplateResponse(request, "menu/add_category.html")

@router.post("/add_category")
async def add_categories_post(title: str = Form(...), description: str = Form(...), db: AsyncSession = Depends(get_db)):
    add_categories = await add_category(title, description, db)
    if isinstance(add_categories, str):
        return {"error", add_categories}

    return RedirectResponse("/", status_code=303)

@router.get("/add_dish")
async def add_dishes(request: Request, db: AsyncSession = Depends(get_db)):
    categories = await all_category(db)
    return template.TemplateResponse(request, "menu/add_dish.html", context={"categories": categories})


@router.post("/add_dish")
async def add_dishes_post(category_id: int = Form(...), calories: int = Form(...), weight: int = Form(...), price: int = Form(...), is_active: bool = Form(False), title: str = Form(...), description: str = Form(...), ingredients: str = Form(...), allergens: str = Form(...), image_upload: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
    image_data = await image_upload.read()
    dish = await add_dish(category_id=category_id, calories=calories, weight=weight, price=price, image=image_data, image_filename=image_upload.filename,  is_active=is_active, title=title, description=description, ingredients=ingredients, allergens=allergens, session=db)
    if isinstance(dish, str):
        return {"error", dish}

    return RedirectResponse("/", status_code=303)


@router.get("/menu")
async def menu(request: Request, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")
    if token:
        user = await get_current_user(token, db)
        language = user.language
        if language is None:
            language = "en"
    else:
        language = get_browser_language(request)

    category_with_dishes = await get_category_with_dishes(db, language)

    print(f"DEBUG: Обрана мова = {language}")
    print(f"DEBUG: Знайдено категорій = {len(category_with_dishes)}")
    return template.TemplateResponse(request, name="menu/menu.html", context={"categories": category_with_dishes, "user_language": language})


@router.get("/menu/category/{slug}")
async def one_category(request: Request, slug: str, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")
    if token:
        user = await get_current_user(token, db)
        if user.language is None:
            language = "en"
        language = user.language
    else:
        language = get_browser_language(request)

    one_category_with_dishes = await get_one_category_with_dishes(db, slug, language)

    return template.TemplateResponse(request, name="menu/category.html", context={"categories": one_category_with_dishes, "user_language": language})


@router.get("/menu/dish/{slug}")
async def one_dish(request: Request, slug: str, db: AsyncSession = Depends(get_db)):
    token = request.cookies.get("access_token")
    if token:
        user = await get_current_user(token, db)
        if user.language is None:
            language = "en"
        language = user.language
    else:
        language = get_browser_language(request)

    dish = await get_one_dish(db, slug, language)

    return template.TemplateResponse(request, name="menu/dish.html", context={"dish": dish, "user_language": language})