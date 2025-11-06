"""Интерфейсы (Protocols) для инверсии зависимостей."""

from src.application.interfaces.password_hasher import IPasswordHasher
from src.application.interfaces.user_repository import IUserRepository

__all__ = ["IPasswordHasher", "IUserRepository"]

