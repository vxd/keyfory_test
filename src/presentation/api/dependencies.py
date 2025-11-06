"""Зависимости для API endpoints."""

from collections.abc import AsyncGenerator

from litestar.datastructures import State
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.use_cases import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUserUseCase,
    ListUsersUseCase,
    UpdateUserUseCase,
)
from src.infrastructure.database.repositories import UserRepository
from src.infrastructure.database.session import get_async_session
from src.infrastructure.security import PasswordHasher


async def provide_db_session(state: State) -> AsyncGenerator[AsyncSession, None]:
    """
    Предоставление сессии БД.

    Args:
        state: Состояние приложения Litestar

    Yields:
        AsyncSession: Асинхронная сессия БД
    """
    async for session in get_async_session():
        yield session


def provide_user_repository(db_session: AsyncSession) -> UserRepository:
    """
    Предоставление репозитория пользователей.

    Args:
        db_session: Сессия БД

    Returns:
        UserRepository: Репозиторий пользователей
    """
    return UserRepository(db_session)


def provide_password_hasher() -> PasswordHasher:
    """
    Предоставление сервиса хеширования паролей.

    Returns:
        PasswordHasher: Сервис хеширования
    """
    return PasswordHasher()


def provide_create_user_use_case(
    user_repository: UserRepository,
    password_hasher: PasswordHasher,
) -> CreateUserUseCase:
    """
    Предоставление use case создания пользователя.

    Args:
        user_repository: Репозиторий пользователей
        password_hasher: Сервис хеширования паролей

    Returns:
        CreateUserUseCase: Use case создания пользователя
    """
    return CreateUserUseCase(user_repository, password_hasher)


def provide_get_user_use_case(user_repository: UserRepository) -> GetUserUseCase:
    """
    Предоставление use case получения пользователя.

    Args:
        user_repository: Репозиторий пользователей

    Returns:
        GetUserUseCase: Use case получения пользователя
    """
    return GetUserUseCase(user_repository)


def provide_list_users_use_case(user_repository: UserRepository) -> ListUsersUseCase:
    """
    Предоставление use case списка пользователей.

    Args:
        user_repository: Репозиторий пользователей

    Returns:
        ListUsersUseCase: Use case списка пользователей
    """
    return ListUsersUseCase(user_repository)


def provide_update_user_use_case(
    user_repository: UserRepository,
    password_hasher: PasswordHasher,
) -> UpdateUserUseCase:
    """
    Предоставление use case обновления пользователя.

    Args:
        user_repository: Репозиторий пользователей
        password_hasher: Сервис хеширования паролей

    Returns:
        UpdateUserUseCase: Use case обновления пользователя
    """
    return UpdateUserUseCase(user_repository, password_hasher)


def provide_delete_user_use_case(user_repository: UserRepository) -> DeleteUserUseCase:
    """
    Предоставление use case удаления пользователя.

    Args:
        user_repository: Репозиторий пользователей

    Returns:
        DeleteUserUseCase: Use case удаления пользователя
    """
    return DeleteUserUseCase(user_repository)

