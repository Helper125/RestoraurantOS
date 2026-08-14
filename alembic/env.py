import asyncio
from logging.config import fileConfig

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import async_engine_from_config

from alembic import context

from app.db.database import DATABASE_URL
from app.db.base import Base
from app.models import *


# Alembic Config object
config = context.config


# Передаємо URL бази даних
config.set_main_option(
    "sqlalchemy.url",
    DATABASE_URL
)


# Налаштування логування Alembic
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Metadata наших SQLAlchemy моделей
target_metadata = Base.metadata


def do_run_migrations(connection):
    """
    Запуск міграцій через синхронне з'єднання,
    яке Alembic отримує від async engine.
    """

    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_offline() -> None:
    """
    Offline режим — без підключення до БД.
    """

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named"
        },
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online() -> None:
    """
    Online режим — підключення до PostgreSQL.
    """

    connectable = async_engine_from_config(
        config.get_section(
            config.config_ini_section,
            {}
        ),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(
            do_run_migrations
        )

    await connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(
        run_migrations_online()
    )