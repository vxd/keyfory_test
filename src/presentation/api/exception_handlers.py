"""Обработчики исключений для API."""

from litestar import Request, Response
from litestar.status_codes import (
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND,
    HTTP_500_INTERNAL_SERVER_ERROR,
)

from src.domain.exceptions import (
    DomainException,
    InvalidPasswordError,
    UserNotFoundError,
    ValidationError,
)


def domain_exception_handler(request: Request, exc: DomainException) -> Response:
    """
    Обработчик доменных исключений.

    Args:
        request: HTTP запрос
        exc: Доменное исключение

    Returns:
        Response: HTTP ответ с ошибкой
    """
    return Response(
        content={"error": exc.message, "detail": str(exc)},
        status_code=HTTP_500_INTERNAL_SERVER_ERROR,
    )


def validation_error_handler(request: Request, exc: ValidationError) -> Response:
    """
    Обработчик ошибок валидации.

    Args:
        request: HTTP запрос
        exc: Ошибка валидации

    Returns:
        Response: HTTP ответ с ошибкой
    """
    return Response(
        content={"error": "Validation error", "detail": exc.message},
        status_code=HTTP_400_BAD_REQUEST,
    )


def invalid_password_error_handler(request: Request, exc: InvalidPasswordError) -> Response:
    """
    Обработчик ошибок некорректного пароля.

    Args:
        request: HTTP запрос
        exc: Ошибка некорректного пароля

    Returns:
        Response: HTTP ответ с ошибкой
    """
    return Response(
        content={"error": "Invalid password", "detail": exc.message},
        status_code=HTTP_400_BAD_REQUEST,
    )


def user_not_found_error_handler(request: Request, exc: UserNotFoundError) -> Response:
    """
    Обработчик ошибок "пользователь не найден".

    Args:
        request: HTTP запрос
        exc: Ошибка "пользователь не найден"

    Returns:
        Response: HTTP ответ с ошибкой
    """
    return Response(
        content={"error": "User not found", "detail": exc.message},
        status_code=HTTP_404_NOT_FOUND,
    )

