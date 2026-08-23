from sqlalchemy import String, Integer, Boolean, Float, DateTime, func, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
import datetime

import enum
from app.db.base import Base

class TableStatus(enum.Enum):
    available = "availabe" # Доступний
    inactive = "inactive" # Неактивний

class ReservationStatus(enum.Enum):
    pending = "pending" # очікуває на розгляд
    confirmed = "confirmed" # підтверджено
    cancelled = "cancelled" # скасовано
    completed = "completed" # завершено
    no_show = "no_show" # не зв'явився


class Table(Base):
    __tablename__ = "tables"

    id: Mapped[int] = mapped_column(primary_key=True)
    number: Mapped[int] = mapped_column(unique=True, nullable=False)
    reservation: Mapped["Reservation"] = relationship(back_populates="table")
    seats: Mapped[int] = mapped_column(nullable=False)
    status: Mapped[TableStatus] = mapped_column(Enum(TableStatus), default="available")


class Reservation(Base):
    __tablename__ = "reservation"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    table_id: Mapped[int] = mapped_column(ForeignKey("tables.id"), nullable=False)
    table: Mapped["Table"] = relationship(back_populates="reservation")
    date: Mapped[datetime.date] = mapped_column(nullable=False)
    time: Mapped[datetime.time] = mapped_column(nullable=False)
    guests: Mapped[int] = mapped_column(nullable=False)
    comments: Mapped[str] = mapped_column(nullable=True)
    status: Mapped[ReservationStatus] = mapped_column(Enum(ReservationStatus), default="pending")
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())