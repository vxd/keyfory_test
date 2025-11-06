"""Контроллер для работы с пользователями."""

from typing import Annotated

from litestar import Controller, delete, get, post, put
from litestar.di import Provide
from litestar.params import Dependency
from litestar.status_codes import (
    HTTP_200_OK,
    HTTP_201_CREATED,
    HTTP_204_NO_CONTENT,
)

from src.application.dtos import CreateUserDTO, UpdateUserDTO
from src.application.use_cases import (
    CreateUserUseCase,
    DeleteUserUseCase,
    GetUserUseCase,
    ListUsersUseCase,
    UpdateUserUseCase,
)
from src.domain.exceptions import UserNotFoundError
from src.presentation.api.dependencies import (
    provide_create_user_use_case,
    provide_db_session,
    provide_delete_user_use_case,
    provide_get_user_use_case,
    provide_list_users_use_case,
    provide_password_hasher,
    provide_update_user_use_case,
    provide_user_repository,
)
from src.presentation.api.mappers.user_mapper import dto_to_response, dtos_to_responses
from src.presentation.api.schemas import CreateUserRequest, UpdateUserRequest, UserResponse


class UserController(Controller):
    """Контроллер для управления пользователями."""

    path = "/api/users"
    tags = ["Users"]

    dependencies = {
        "db_session": Provide(provide_db_session),
        "user_repository": Provide(provide_user_repository),
        "password_hasher": Provide(provide_password_hasher),
        "create_user_use_case": Provide(provide_create_user_use_case),
        "get_user_use_case": Provide(provide_get_user_use_case),
        "list_users_use_case": Provide(provide_list_users_use_case),
        "update_user_use_case": Provide(provide_update_user_use_case),
        "delete_user_use_case": Provide(provide_delete_user_use_case),
    }

    @post(
        path="/",
        status_code=HTTP_201_CREATED,
        summary="Создать пользователя",
        description="Создание нового пользователя с указанными данными",
    )
    async def create_user(
        self,
        data: CreateUserRequest,
        create_user_use_case: Annotated[CreateUserUseCase, Dependency()],
    ) -> UserResponse:
        """
        Создание нового пользователя.

        Args:
            data: Данные для создания пользователя
            create_user_use_case: Use case создания пользователя

        Returns:
            UserResponse: Созданный пользователь
        """
        dto = CreateUserDTO(
            name=data.name,
            surname=data.surname,
            password=data.password,
        )

        user_dto = await create_user_use_case.execute(dto)

        return dto_to_response(user_dto)

    @get(
        path="/",
        status_code=HTTP_200_OK,
        summary="Получить список пользователей",
        description="Получение списка всех пользователей с пагинацией",
    )
    async def list_users(
        self,
        list_users_use_case: Annotated[ListUsersUseCase, Dependency()],
        skip: int = 0,
        limit: int = 100,
    ) -> list[UserResponse]:
        """
        Получение списка пользователей.

        Args:
            list_users_use_case: Use case списка пользователей
            skip: Количество записей для пропуска
            limit: Максимальное количество записей

        Returns:
            list[UserResponse]: Список пользователей
        """
        users_dto = await list_users_use_case.execute(skip=skip, limit=limit)

        return dtos_to_responses(users_dto)

    @get(
        path="/{user_id:int}",
        status_code=HTTP_200_OK,
        summary="Получить пользователя",
        description="Получение данных пользователя по ID",
        raises=[UserNotFoundError],
    )
    async def get_user(
        self,
        user_id: int,
        get_user_use_case: Annotated[GetUserUseCase, Dependency()],
    ) -> UserResponse:
        """
        Получение пользователя по ID.

        Args:
            user_id: ID пользователя
            get_user_use_case: Use case получения пользователя

        Returns:
            UserResponse: Данные пользователя

        Raises:
            UserNotFoundError: Если пользователь не найден
        """
        user_dto = await get_user_use_case.execute(user_id)

        return dto_to_response(user_dto)

    @put(
        path="/{user_id:int}",
        status_code=HTTP_200_OK,
        summary="Обновить пользователя",
        description="Обновление данных пользователя по ID",
        raises=[UserNotFoundError],
    )
    async def update_user(
        self,
        user_id: int,
        data: UpdateUserRequest,
        update_user_use_case: Annotated[UpdateUserUseCase, Dependency()],
    ) -> UserResponse:
        """
        Обновление пользователя.

        Args:
            user_id: ID пользователя
            data: Данные для обновления
            update_user_use_case: Use case обновления пользователя

        Returns:
            UserResponse: Обновленный пользователь

        Raises:
            UserNotFoundError: Если пользователь не найден
        """
        dto = UpdateUserDTO(
            name=data.name,
            surname=data.surname,
            password=data.password,
        )

        user_dto = await update_user_use_case.execute(user_id, dto)

        return dto_to_response(user_dto)

    @delete(
        path="/{user_id:int}",
        status_code=HTTP_204_NO_CONTENT,
        summary="Удалить пользователя",
        description="Удаление пользователя по ID",
        raises=[UserNotFoundError],
    )
    async def delete_user(
        self,
        user_id: int,
        delete_user_use_case: Annotated[DeleteUserUseCase, Dependency()],
    ) -> None:
        """
        Удаление пользователя.

        Args:
            user_id: ID пользователя
            delete_user_use_case: Use case удаления пользователя

        Raises:
            UserNotFoundError: Если пользователь не найден
        """
        await delete_user_use_case.execute(user_id)

