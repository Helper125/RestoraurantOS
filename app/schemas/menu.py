from datetime import datetime
from pydantic import BaseModel, Field

class CategorySchema(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    slug: str = Field(min_length=5)
    description: str = Field(min_length=10, max_length=1000)


class DisheSchema(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    category_id: int
    slug: str = Field(min_length=5)
    description: str = Field(min_length=10, max_length=1000)
    ingredients: str
    allergens: str
    colories: int
    weight: int
    price: int
    image: str
    is_active: bool