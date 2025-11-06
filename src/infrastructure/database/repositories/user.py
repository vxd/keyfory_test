"""Репозиторий для работы с пользователями."""

from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities import User
from src.infrastructure.database.models import UserModel


class UserRepository:
    """Репозиторий для работы с пользователями в БД."""

    def __init__(self, session: AsyncSession) -> None:
        """
        Инициализация репозитория.

        Args:
            session: Асинхронная сессия SQLAlchemy
        """
        self._session = session

    async def create(self, user: User) -> User:
        """
        Создание пользователя в БД.

        Args:
            user: Доменная сущность пользователя

        Returns:
            User: Созданный пользователь с ID из БД
        """
        user_model = UserModel(
            name=user.name,
            surname=user.surname,
            password_hash=user.password_hash,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

        self._session.add(user_model)
        await self._session.flush()
        await self._session.refresh(user_model)

        return self._model_to_entity(user_model)

    async def get_by_id(self, user_id: int) -> User | None:
        """
        Получение пользователя по ID.

        Args:
            user_id: ID пользователя

        Returns:
            User | None: Пользователь или None
        """
        result = await self._session.execute(
            select(UserModel).where(UserModel.id == user_id)
        )
        user_model = result.scalar_one_or_none()

        return self._model_to_entity(user_model) if user_model else None

    async def get_all(self, skip: int = 0, limit: int = 100) -> list[User]:
        """
        Получение списка всех пользователей.

        Args:
            skip: Количество записей для пропуска
            limit: Максимальное количество записей

        Returns:
            list[User]: Список пользователей
        """
        result = await self._session.execute(
            select(UserModel).offset(skip).limit(limit).order_by(UserModel.id)
        )
        user_models = result.scalars().all()

        return [self._model_to_entity(model) for model in user_models]

    async def update(self, user: User) -> User:
        """
        Обновление пользователя в БД.

        Args:
            user: Доменная сущность пользователя

        Returns:
            User: Обновленный пользователь
        """
        result = await self._session.execute(
            select(UserModel).where(UserModel.id == user.id)
        )
        user_model = result.scalar_one_or_none()

        if user_model:
            user_model.name = user.name
            user_model.surname = user.surname
            user_model.password_hash = user.password_hash
            user_model.updated_at = user.updated_at

            await self._session.flush()
            await self._session.refresh(user_model)

            return self._model_to_entity(user_model)

        return user

    async def delete(self, user_id: int) -> bool:
        """
        Удаление пользователя из БД.

        Args:
            user_id: ID пользователя

        Returns:
            bool: True если успешно удален
        """
        result = await self._session.execute(
            select(UserModel).where(UserModel.id == user_id)
        )
        user_model = result.scalar_one_or_none()

        if user_model:
            await self._session.delete(user_model)
            await self._session.flush()
            return True

        return False

    # exists_by_id удалён как избыточный: используйте delete() с булевым возвратом

    @staticmethod
    def _model_to_entity(model: UserModel) -> User:
        """
        Преобразование модели БД в доменную сущность.

        Args:
            model: Модель пользователя из БД

        Returns:
            User: Доменная сущность пользователя
        """
        return User(
            id=model.id,
            name=model.name,
            surname=model.surname,
            password_hash=model.password_hash,
            created_at=model.created_at.replace(tzinfo=None) if model.created_at else datetime.utcnow(),
            updated_at=model.updated_at.replace(tzinfo=None) if model.updated_at else datetime.utcnow(),
        )

