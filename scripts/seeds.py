"""Скрипт заполнения базы данных тестовыми данными."""

import asyncio

from src.application.dtos import CreateUserDTO
from src.application.use_cases import CreateUserUseCase
from src.infrastructure.database.repositories import UserRepository
from src.infrastructure.database.session import get_async_session
from src.infrastructure.security import PasswordHasher


async def seed_users() -> None:
    """Заполнение базы данных тестовыми пользователями."""
    test_users = [
        CreateUserDTO(
            name="Иван",
            surname="Иванов",
            password="Password123",
        ),
        CreateUserDTO(
            name="Мария",
            surname="Петрова",
            password="SecurePass456",
        ),
        CreateUserDTO(
            name="Алексей",
            surname="Сидоров",
            password="StrongPass789",
        ),
        CreateUserDTO(
            name="Елена",
            surname="Козлова",
            password="TestPass321",
        ),
        CreateUserDTO(
            name="Дмитрий",
            surname="Новиков",
            password="MyPass654",
        ),
    ]

    async for session in get_async_session():
        repository = UserRepository(session)
        hasher = PasswordHasher()
        use_case = CreateUserUseCase(repository, hasher)

        created_count = 0
        for dto in test_users:
            try:
                user = await use_case.execute(dto)
                created_count += 1
                print(f"[OK] Создан пользователь: {user.name} {user.surname} (ID: {user.id})")
            except Exception as e:
                await session.rollback()
                print(f"[ERROR] Ошибка при создании пользователя {dto.name} {dto.surname}: {e}")

        await session.commit()
        print(f"\nУспешно создано пользователей: {created_count}/{len(test_users)}")
        break


if __name__ == "__main__":
    asyncio.run(seed_users())

