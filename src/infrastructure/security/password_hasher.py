"""Сервис хеширования паролей."""

import bcrypt


class PasswordHasher:
    """Сервис для хеширования и проверки паролей с использованием bcrypt."""

    def hash(self, password: str) -> str:
        """
        Хеширование пароля.

        Args:
            password: Исходный пароль

        Returns:
            str: Хеш пароля
        """
        # Преобразуем пароль в bytes
        password_bytes = password.encode("utf-8")
        # Генерируем salt и хешируем пароль
        salt = bcrypt.gensalt()
        password_hash = bcrypt.hashpw(password_bytes, salt)
        # Возвращаем строку
        return password_hash.decode("utf-8")

    def verify(self, password: str, password_hash: str) -> bool:
        """
        Проверка пароля.

        Args:
            password: Исходный пароль
            password_hash: Хеш для проверки

        Returns:
            bool: True если пароль совпадает
        """
        # Преобразуем в bytes
        password_bytes = password.encode("utf-8")
        password_hash_bytes = password_hash.encode("utf-8")
        # Проверяем пароль
        return bcrypt.checkpw(password_bytes, password_hash_bytes)

