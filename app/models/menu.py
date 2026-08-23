from sqlalchemy import String, DateTime, ForeignKey, func, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
import datetime

from app.db.base import Base

class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[dict] = mapped_column(JSONB, unique=True, nullable=False, default=dict)
    dish: Mapped[List["Dish"]] = relationship(back_populates="category")
    slug: Mapped[str] = mapped_column(unique=True, nullable=False)
    description: Mapped[dict] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Dish(Base):
    __tablename__ = "dishes"
    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    category: Mapped["Category"] = relationship(back_populates="dish")
    dishtranslation: Mapped[List["DishTranslation"]] = relationship(back_populates="dish")
    slug: Mapped[str] = mapped_column(unique=True, nullable=False)
    calories: Mapped[int] = mapped_column(nullable=False)
    weight: Mapped[int] = mapped_column(nullable=False)
    price: Mapped[float] = mapped_column(nullable=False)
    image: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column()
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class DishTranslation(Base):
    __tablename__ = "dishtranslation"

    __table_args__ = (
        UniqueConstraint(
            "dish_id",
            "language",
            name="uq_dish_translation_language"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    dish_id: Mapped[int] = mapped_column(ForeignKey("dishes.id"), nullable=False)
    dish: Mapped["Dish"] = relationship(back_populates="dishtranslation")
    language: Mapped[str] = mapped_column(nullable=False)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(1000), nullable=False)
    ingredients: Mapped[str] = mapped_column(nullable=False)
    allergens: Mapped[str] = mapped_column(nullable=False)