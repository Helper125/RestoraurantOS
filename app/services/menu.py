from app.models.menu import Category, Dish, DishTranslation
from app.schemas.menu import I18nString, CategorySchema, DisheSchema
from app.repositories.menu import CategoryDB, DishDB

from deep_translator import GoogleTranslator
from pathlib import Path
import uuid


UPLOAD_DIR = Path("static/uploads/dishes")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


async def translator(text: str):
    translated_en = GoogleTranslator(source="auto", target="en").translate(text)
    translated_de = GoogleTranslator(source="auto", target="de").translate(text)

    return {"en": translated_en, "de": translated_de}


async def add_category(title, description, session):
    categorydb = CategoryDB(session)
    search = await categorydb.db_search_category(title)
    if search is None:
        return "This category created"

    title_translate = await translator(title)
    description_translate = await translator(description)


    slug = title_translate["en"].replace(" ", "-")
    data = CategorySchema(
        title={
            "uk": title,
            "en": title_translate["en"],
            "de": title_translate["de"]
        },
        description={
            "uk": description,
            "en": description_translate["en"],
            "de": description_translate["de"]
        },
        slug=slug
    )
    add = await categorydb.db_add_category(data.title.uk, data.title.en, data.title.de, slug, data.description.uk, data.description.en, data.description.de)
    return add

async def add_dish(category_id: int, calories: int, weight: int, price: int, image: bytes, image_filename: str, is_active: bool, title: str, description: str, ingredients: str, allergens: str, session):
    dishdb = DishDB(session)
    dish_in_db_or_no = await dishdb.db_is_dish_in_db(title)
    if dish_in_db_or_no:
        return "This dish in database"

    extension = Path(image_filename).suffix
    filename = f"{uuid.uuid4()}{extension}"

    file_path = UPLOAD_DIR / filename

    with file_path.open("wb") as butter:
        butter.write(image)

    image_path = f"/static/uploads/dishes/{filename}"

    title_translate = await translator(title)

    description_translate = await translator(description)
    ingredients_translate = await translator(ingredients)
    allergens_translate = await translator(allergens)

    data = DisheSchema(
        title={
            "uk": title,
            "en": title_translate["en"],
            "de": title_translate["de"]
        },
        description={
            "uk": description,
            "en": description_translate["en"],
            "de": description_translate["de"]
        },
        ingredients={
            "uk": ingredients,
            "en": ingredients_translate["en"],
            "de": ingredients_translate["de"]
        },
        allergens={
            "uk": allergens,
            "en": allergens_translate["en"],
            "de": allergens_translate["de"]
        },
        calories=calories,
        weight=weight,
        price=price,
        is_active=is_active
    )

    slug = data.title.en.replace(" ", "-")
    
    adddish = await dishdb.db_add_dish(category_id=category_id, slug=slug, calories=data.calories, weight=data.weight, price=data.price, image=image_path, is_active=data.is_active)

    add_dish_translation_uk = await dishdb.db_add_dishtranslation(dish_id=adddish.id, language="uk", title=data.title.uk, description=data.description.uk, ingredients=data.ingredients.uk, allergens=data.allergens.uk)
    add_dish_translation_en = await dishdb.db_add_dishtranslation(dish_id=adddish.id, language="en", title=data.title.en, description=data.description.en, ingredients=data.ingredients.en, allergens=data.allergens.en)
    add_dish_translation_de = await dishdb.db_add_dishtranslation(dish_id=adddish.id, language="de", title=data.title.de, description=data.description.de, ingredients=data.ingredients.de, allergens=data.allergens.de)

    return {"uk": add_dish_translation_uk, "en": add_dish_translation_en, "de": add_dish_translation_de}


async def all_category(session):
    all_categories = await CategoryDB(session).db_all_category()
    return all_categories


async def all_dish(session):
    all_dishes = await DishDB(session).db_all_dish_in_db()
    return all_dishes


async def get_category_with_dishes(session, language):
    get_category = await CategoryDB(session).db_get_category_with_dishes(language)
    return get_category


async def get_one_category_with_dishes(session, category_slug, language):
    get_one_category = await CategoryDB(session).db_get_one_category_with_dishes(category_slug, language)
    return get_one_category


async def get_one_dish(session, dish_slug, language):
    get_dish = await DishDB(session).db_get_one_dish(dish_slug, language)
    return get_dish