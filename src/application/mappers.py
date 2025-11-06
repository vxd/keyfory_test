"""Мапперы уровня приложения."""

from collections.abc import Iterable

from src.application.dtos import UserDTO
from src.domain.entities import User


def user_to_dto(user: User) -> UserDTO:
    """Преобразование доменной сущности пользователя в DTO уровня приложения."""
    return UserDTO(
        id=user.id,
        name=user.name,
        surname=user.surname,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


def users_to_dtos(users: Iterable[User]) -> list[UserDTO]:
    """Пакетное преобразование пользователей в DTO."""
    return [user_to_dto(u) for u in users]


