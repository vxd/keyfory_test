"""Интерфейс репозитория пользователей."""

from typing import Protocol

from src.domain.entities import User


class IUserRepository(Protocol):
    """Интерфейс репозитория для работы с пользователями."""

    async def create(self, user: User) -> User:
        """
        Создание пользователя.

        Args:
            user: Доменная сущность пользователя

        Returns:
            User: Созданный пользователь
        """
        ...

    async def get_by_id(self, user_id: int) -> User | None:
        """
        Получение пользователя по ID.

        Args:
            user_id: ID пользователя

        Returns:
            User | None: Пользователь или None
        """
        ...

    async def get_all(self, skip: int = 0, limit: int = 100) -> list[User]:
        """
        Получение списка всех пользователей.

        Args:
            skip: Количество записей для пропуска
            limit: Максимальное количество записей

        Returns:
            list[User]: Список пользователей
        """
        ...

    async def update(self, user: User) -> User:
        """
        Обновление пользователя.

        Args:
            user: Доменная сущность пользователя

        Returns:
            User: Обновленный пользователь
        """
        ...

    async def delete(self, user_id: int) -> bool:
        """
        Удаление пользователя.

        Args:
            user_id: ID пользователя

        Returns:
            bool: True если успешно удален
        """
        ...

    # exists_by_id удалён как избыточный: используйте delete() с булевым возвратом

