"""Use Case для получения списка пользователей."""

from src.application.dtos import UserDTO
from src.application.interfaces import IUserRepository
from src.application.mappers import users_to_dtos


class ListUsersUseCase:
    """Interactor для получения списка пользователей."""

    def __init__(self, user_repository: IUserRepository) -> None:
        """
        Инициализация use case.

        Args:
            user_repository: Репозиторий пользователей
        """
        self._user_repository = user_repository

    async def execute(self, skip: int = 0, limit: int = 100) -> list[UserDTO]:
        """
        Выполнение use case получения списка пользователей.

        Args:
            skip: Количество записей для пропуска
            limit: Максимальное количество записей

        Returns:
            list[UserDTO]: Список пользователей
        """
        users = await self._user_repository.get_all(skip=skip, limit=limit)

        return users_to_dtos(users)

