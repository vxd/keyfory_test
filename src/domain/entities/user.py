"""Доменная сущность пользователя."""

from datetime import datetime
from typing import Self


class User:
    """
    Доменная сущность пользователя.

    Представляет основную бизнес-логику работы с пользователем.
    """

    def __init__(
        self,
        id: int,  # noqa: A002
        name: str,
        surname: str,
        password_hash: str,
        created_at: datetime,
        updated_at: datetime,
    ) -> None:
        """
        Инициализация пользователя.

        Args:
            id: Уникальный идентификатор
            name: Имя пользователя
            surname: Фамилия пользователя
            password_hash: Хеш пароля
            created_at: Дата создания
            updated_at: Дата обновления
        """
        self.id = id
        self.name = name
        self.surname = surname
        self.password_hash = password_hash
        self.created_at = created_at
        self.updated_at = updated_at

    def update_info(self, name: str | None = None, surname: str | None = None) -> Self:
        """
        Обновление информации о пользователе.

        Args:
            name: Новое имя (опционально)
            surname: Новая фамилия (опционально)

        Returns:
            Self: Обновленный экземпляр пользователя
        """
        if name is not None:
            self.name = name
        if surname is not None:
            self.surname = surname
        self.updated_at = datetime.utcnow()
        return self

    def update_password(self, new_password_hash: str) -> Self:
        """
        Обновление пароля пользователя.

        Args:
            new_password_hash: Новый хеш пароля

        Returns:
            Self: Обновленный экземпляр пользователя
        """
        self.password_hash = new_password_hash
        self.updated_at = datetime.utcnow()
        return self

    def __repr__(self) -> str:
        """Строковое представление пользователя."""
        return f"User(id={self.id}, name={self.name}, surname={self.surname})"

    def __eq__(self, other: object) -> bool:
        """Сравнение пользователей по ID."""
        if not isinstance(other, User):
            return False
        return self.id == other.id

