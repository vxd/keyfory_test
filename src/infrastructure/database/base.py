"""Базовые классы для работы с БД."""

from advanced_alchemy.base import BigIntBase
from sqlalchemy.orm import DeclarativeBase


class Base(BigIntBase, DeclarativeBase):
    """Базовый класс для моделей SQLAlchemy."""

    pass

