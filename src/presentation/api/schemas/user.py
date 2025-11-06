"""Схемы для работы с пользователями."""

from datetime import datetime

from pydantic import BaseModel, Field


class CreateUserRequest(BaseModel):
    """Схема запроса на создание пользователя."""

    name: str = Field(..., min_length=1, max_length=100, description="Имя пользователя")
    surname: str = Field(..., min_length=1, max_length=100, description="Фамилия пользователя")
    password: str = Field(..., min_length=8, description="Пароль (минимум 8 символов)")

    model_config = {"json_schema_extra": {
        "example": {
            "name": "Иван",
            "surname": "Иванов",
            "password": "SecurePass123",
        }
    }}


class UpdateUserRequest(BaseModel):
    """Схема запроса на обновление пользователя."""

    name: str | None = Field(None, min_length=1, max_length=100, description="Имя пользователя")
    surname: str | None = Field(None, min_length=1, max_length=100, description="Фамилия пользователя")
    password: str | None = Field(None, min_length=8, description="Пароль (минимум 8 символов)")

    model_config = {"json_schema_extra": {
        "example": {
            "name": "Петр",
            "surname": "Петров",
        }
    }}


class UserResponse(BaseModel):
    """Схема ответа с данными пользователя."""

    id: int = Field(..., description="Уникальный идентификатор")
    name: str = Field(..., description="Имя пользователя")
    surname: str = Field(..., description="Фамилия пользователя")
    created_at: datetime = Field(..., description="Дата создания (UTC)")
    updated_at: datetime = Field(..., description="Дата обновления (UTC)")

    model_config = {"json_schema_extra": {
        "example": {
            "id": 1,
            "name": "Иван",
            "surname": "Иванов",
            "created_at": "2024-01-01T12:00:00",
            "updated_at": "2024-01-01T12:00:00",
        }
    }}

