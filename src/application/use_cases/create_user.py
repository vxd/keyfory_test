"""Use Case для создания пользователя."""

from datetime import datetime

from src.application.dtos import CreateUserDTO, UserDTO
from src.application.interfaces import IPasswordHasher, IUserRepository
from src.application.mappers import user_to_dto
from src.domain.entities import User
from src.domain.value_objects import Password


class CreateUserUseCase:
    """Interactor для создания нового пользователя."""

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

    async def execute(self, dto: CreateUserDTO) -> UserDTO:
        """
        Выполнение use case создания пользователя.

        Args:
            dto: DTO с данными для создания пользователя

        Returns:
            UserDTO: Созданный пользователь

        Raises:
            InvalidPasswordError: Если пароль не соответствует требованиям
        """
        # Валидация пароля через Value Object
        password = Password(dto.password)

        # Хеширование пароля
        password_hash = self._password_hasher.hash(password.value)

        # Создание доменной сущности
        now = datetime.utcnow()
        user = User(
            id=0,  # ID будет присвоен БД
            name=dto.name,
            surname=dto.surname,
            password_hash=password_hash,
            created_at=now,
            updated_at=now,
        )

        # Сохранение в репозиторий
        created_user = await self._user_repository.create(user)

        # Маппинг в DTO
        return user_to_dto(created_user)

