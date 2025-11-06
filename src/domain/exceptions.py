"""Доменные исключения."""

from litestar.status_codes import (
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_500_INTERNAL_SERVER_ERROR,
)


class DomainException(Exception):
    """Базовое доменное исключение."""

    status_code: int = HTTP_500_INTERNAL_SERVER_ERROR

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)


class ValidationError(DomainException):
    """Ошибка валидации доменной модели."""

    status_code: int = HTTP_400_BAD_REQUEST


class UserAlreadyExistsError(DomainException):
    """Пользователь уже существует."""

    pass


class UserNotFoundError(DomainException):
    """Пользователь не найден."""

    status_code: int = HTTP_404_NOT_FOUND


class InvalidPasswordError(ValidationError):
    """Некорректный пароль."""

    status_code: int = HTTP_400_BAD_REQUEST

