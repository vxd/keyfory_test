"""Мапперы уровня презентации для пользователей."""

from collections.abc import Iterable

from src.application.dtos import UserDTO
from src.presentation.api.schemas import UserResponse


def dto_to_response(dto: UserDTO) -> UserResponse:
    """Преобразование DTO пользователя в модель ответа API."""
    return UserResponse(
        id=dto.id,
        name=dto.name,
        surname=dto.surname,
        created_at=dto.created_at,
        updated_at=dto.updated_at,
    )


def dtos_to_responses(dtos: Iterable[UserDTO]) -> list[UserResponse]:
    """Пакетное преобразование DTO в модели ответа."""
    return [dto_to_response(d) for d in dtos]


