from pydantic import BaseModel, Field
from typing import Optional

class I18nString(BaseModel):
    uk: str = Field(min_length=3, max_length=1000)
    en: str = Field(min_length=3, max_length=1000)
    de: Optional[str] = Field(default=None, min_length=3, max_length=100)

class CategorySchema(BaseModel):
    title: I18nString
    slug: str = Field(min_length=5)
    description: I18nString

class I18nDish(BaseModel):
    uk: str
    en: str
    de: str

class DisheSchema(BaseModel):
    title: I18nDish
    description: I18nDish
    ingredients: I18nDish
    allergens: I18nDish
    calories: int
    weight: int
    price: float
    is_active: bool