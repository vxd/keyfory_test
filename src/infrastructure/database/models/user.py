"""Модель пользователя для БД."""

from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.database.base import Base


class UserModel(Base):
    """
    Модель пользователя в БД.

    Attributes:
        id: Уникальный идентификатор
        name: Имя пользователя
        surname: Фамилия пользователя
        password_hash: Хеш пароля
        created_at: Дата создания (UTC)
        updated_at: Дата обновления (UTC)
    """

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)

    name: Mapped[str] = mapped_column(Text, nullable=False, index=True)
    surname: Mapped[str] = mapped_column(Text, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    def __repr__(self) -> str:
        """Строковое представление модели."""
        return f"UserModel(id={self.id}, name={self.name}, surname={self.surname})"

