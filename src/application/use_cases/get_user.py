"""Use Case для получения пользователя."""

from src.application.dtos import UserDTO
from src.application.interfaces import IUserRepository
from src.application.mappers import user_to_dto
from src.domain.exceptions import UserNotFoundError


class GetUserUseCase:
    """Interactor для получения пользователя по ID."""

    def __init__(self, user_repository: IUserRepository) -> None:
        """
        Инициализация use case.

        Args:
            user_repository: Репозиторий пользователей
        """
        self._user_repository = user_repository

    async def execute(self, user_id: int) -> UserDTO:
        """
        Выполнение use case получения пользователя.

        Args:
            user_id: ID пользователя

        Returns:
            UserDTO: Данные пользователя

        Raises:
            UserNotFoundError: Если пользователь не найден
        """
        user = await self._user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError(f"Пользователь с ID {user_id} не найден")

        return user_to_dto(user)

