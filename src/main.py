"""Точка входа в приложение."""

from litestar import Litestar
from litestar.openapi import OpenAPIConfig
from litestar.openapi.plugins import SwaggerRenderPlugin

from src.config.settings import get_settings
from src.domain.exceptions import (
    DomainException,
    InvalidPasswordError,
    UserNotFoundError,
    ValidationError,
)
from src.presentation.api.controllers import UserController
from src.presentation.api.exception_handlers import (
    domain_exception_handler,
    invalid_password_error_handler,
    user_not_found_error_handler,
    validation_error_handler,
)

settings = get_settings()


def create_app() -> Litestar:
    """
    Создание и конфигурация приложения Litestar.

    Returns:
        Litestar: Сконфигурированное приложение
    """
    return Litestar(
        route_handlers=[UserController],
        openapi_config=OpenAPIConfig(
            title="Keyfory API",
            version="1.0.0",
            description="REST API для управления пользователями",
            render_plugins=[SwaggerRenderPlugin()],
        ),
        exception_handlers={
            DomainException: domain_exception_handler,
            ValidationError: validation_error_handler,
            InvalidPasswordError: invalid_password_error_handler,
            UserNotFoundError: user_not_found_error_handler,
        },
        debug=settings.debug,
    )


app = create_app()

