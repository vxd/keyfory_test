"""Скрипт создания тестового пользователя."""

import asyncio

from src.application.dtos import CreateUserDTO
from src.application.use_cases import CreateUserUseCase
from src.infrastructure.database.repositories import UserRepository
from src.infrastructure.database.session import get_async_session
from src.infrastructure.security import PasswordHasher


async def create_test_user() -> None:
    """Создание тестового пользователя."""
    async for session in get_async_session():
        repository = UserRepository(session)
        hasher = PasswordHasher()
        use_case = CreateUserUseCase(repository, hasher)

        dto = CreateUserDTO(
            name="Тестовый",
            surname="Пользователь",
            password="TestPass123",
        )

        user = await use_case.execute(dto)

        print(f"✅ Создан тестовый пользователь: {user.name} {user.surname} (ID: {user.id})")
        break


if __name__ == "__main__":
    asyncio.run(create_test_user())

