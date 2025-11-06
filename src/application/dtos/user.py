"""DTOs для работы с пользователями."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateUserDTO:
    """DTO для создания пользователя."""

    name: str
    surname: str
    password: str


@dataclass
class UpdateUserDTO:
    """DTO для обновления пользователя."""

    name: str | None = None
    surname: str | None = None
    password: str | None = None


@dataclass
class UserDTO:
    """DTO для представления пользователя."""

    id: int
    name: str
    surname: str
    created_at: datetime
    updated_at: datetime

