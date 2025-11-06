"""Use Case для удаления пользователя."""

from src.application.interfaces import IUserRepository
from src.domain.exceptions import UserNotFoundError


class DeleteUserUseCase:
    """Interactor для удаления пользователя."""

    def __init__(self, user_repository: IUserRepository) -> None:
        """
        Инициализация use case.

        Args:
            user_repository: Репозиторий пользователей
        """
        self._user_repository = user_repository

    async def execute(self, user_id: int) -> None:
        """
        Выполнение use case удаления пользователя.

        Args:
            user_id: ID пользователя

        Raises:
            UserNotFoundError: Если пользователь не найден
        """
        deleted = await self._user_repository.delete(user_id)

        if not deleted:
            raise UserNotFoundError(f"Пользователь с ID {user_id} не найден")

