"""Use Case для обновления пользователя."""

from src.application.dtos import UpdateUserDTO, UserDTO
from src.application.interfaces import IPasswordHasher, IUserRepository
from src.application.mappers import user_to_dto
from src.domain.exceptions import UserNotFoundError
from src.domain.value_objects import Password


class UpdateUserUseCase:
    """Interactor для обновления данных пользователя."""

    def __init__(
        self,
        user_repository: IUserRepository,
        password_hasher: IPasswordHasher,
    ) -> None:
        """
        Инициализация use case.

        Args:
            user_repository: Репозиторий пользователей
            password_hasher: Сервис хеширования паролей
        """
        self._user_repository = user_repository
        self._password_hasher = password_hasher

    async def execute(self, user_id: int, dto: UpdateUserDTO) -> UserDTO:
        """
        Выполнение use case обновления пользователя.

        Args:
            user_id: ID пользователя
            dto: DTO с данными для обновления

        Returns:
            UserDTO: Обновленный пользователь

        Raises:
            UserNotFoundError: Если пользователь не найден
            InvalidPasswordError: Если пароль не соответствует требованиям
        """
        user = await self._user_repository.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError(f"Пользователь с ID {user_id} не найден")

        # Обновление основной информации
        if dto.name is not None or dto.surname is not None:
            user.update_info(name=dto.name, surname=dto.surname)

        # Обновление пароля
        if dto.password is not None:
            password = Password(dto.password)
            password_hash = self._password_hasher.hash(password.value)
            user.update_password(password_hash)

        # Сохранение изменений
        updated_user = await self._user_repository.update(user)

        return user_to_dto(updated_user)

