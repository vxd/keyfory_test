"""Интерфейс для работы с хешированием паролей."""

from typing import Protocol


class IPasswordHasher(Protocol):
    """Интерфейс для хеширования и проверки паролей."""

    def hash(self, password: str) -> str:
        """
        Хеширование пароля.

        Args:
            password: Исходный пароль

        Returns:
            str: Хеш пароля
        """
        ...

    def verify(self, password: str, password_hash: str) -> bool:
        """
        Проверка пароля.

        Args:
            password: Исходный пароль
            password_hash: Хеш для проверки

        Returns:
            bool: True если пароль совпадает
        """
        ...

