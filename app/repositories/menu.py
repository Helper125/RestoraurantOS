from sqlalchemy import select, cast, String
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.menu import Category, Dish, DishTranslation

class CategoryDB:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def db_add_category(self, title_uk, title_en, title_de, slug, description_uk, description_en, description_de):
        category = Category(title={"uk": title_uk, "en": title_en, "de": title_de}, slug=slug, description={"uk": description_uk, "en": description_en, "de": description_de})
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        return category

    async def db_search_category(self, title_uk):
        search_category = select(Category).where(cast(Category.title["uk"], String) == title_uk)
        execute_category = await self.db.execute(search_category)
        return execute_category.scalar_one_or_none()

    async def db_all_category(self):
        category = select(Category)
        category_scalar = await self.db.scalars(category)
        all_category = category_scalar.all()
        return all_category

    async def db_get_category_with_dishes(self, language):
        category = await self.db.execute(select(Category).join(Dish.dishtranslation).options(selectinload(Category.dish).selectinload(Dish.dishtranslation.and_(DishTranslation.language == language))))
        result = category.scalars().unique().all()
        return result

    async def db_get_one_category_with_dishes(self, category_slug, language):
        category = await self.db.execute(select(Category).join(Dish.dishtranslation).options(selectinload(Category.dish).selectinload(Dish.dishtranslation.and_(DishTranslation.language == language))).where(Category.slug == category_slug))
        return category.scalars().unique().all()

    async def db_delete_category(self, category_id):
        category = select(Category).where(Category.id == category_id)
        await self.db.delete(category)
        await self.db.commit()

    async def db_update_category(self, category_id, title_uk, description_uk, title_en, description_en, title_de, description_de):
        edit = select(Category).where(Category.id == category_id)
        category = await self.db.scalar(edit)
        if title_uk is not None and not category.title["uk"] == title_uk:
            category.title["uk"] = title_uk
            category.title["en"] = title_en
            category.title["de"] = title_de

        if description_uk is not None and not category.description["uk"] == description_uk:
            category.description["uk"] = description_uk
            category.description["en"] = description_en
            category.description["de"] = description_de

        await self.db.commit()
        await self.db.refresh(category)

class DishDB:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def db_add_dish(self, category_id, slug, calories, weight, price, image, is_active):
        dish = Dish(category_id=category_id, slug=slug, calories=calories, weight=weight, price=price, image=image, is_active=is_active)
        self.db.add(dish)
        await self.db.commit()
        await self.db.refresh(dish)
        return dish

    async def db_add_dishtranslation(self, dish_id, language, title, description, ingredients, allergens):
        dishtranslation = DishTranslation(dish_id=dish_id, language=language, title=title, description=description, ingredients=ingredients, allergens=allergens)
        self.db.add(dishtranslation)
        await self.db.commit()
        await self.db.refresh(dishtranslation)
        return dishtranslation

    async def db_is_dish_in_db(self, title):
        dish = select(DishTranslation).where(DishTranslation.title == title)
        result = await self.db.scalar(dish)
        return result is not None

    async def db_all_dish_in_db(self):
        dishes = await self.db.scalars(select(DishTranslation).options(selectinload(DishTranslation.dish)))
        result = dishes.all()
        return result


    async def db_get_one_dish(self, slug, language):
        dish = await self.db.execute(select(Dish).options(selectinload(Dish.dishtranslation.and_(DishTranslation.language == language))).where(Dish.slug == slug))
        return dish.scalar()