"""Скрипт инициализации базы данных."""

import asyncio

from sqlalchemy.ext.asyncio import create_async_engine

from src.config.settings import get_settings
from src.infrastructure.database.base import Base
from src.infrastructure.database.models import UserModel  # noqa: F401


async def init_db() -> None:
    """Создание таблиц в базе данных."""
    settings = get_settings()

    engine = create_async_engine(settings.database_url, echo=True)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    await engine.dispose()

    print("[OK] База данных инициализирована успешно!")


if __name__ == "__main__":
    asyncio.run(init_db())

