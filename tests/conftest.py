"""Общие фикстуры для тестов."""

from collections.abc import AsyncGenerator

import pytest
from httpx import AsyncClient
from litestar import Litestar
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker

from src.infrastructure.database.base import Base
from src.main import create_app

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="session")
def anyio_backend():
    """Настройка backend для anyio."""
    return "asyncio"


@pytest.fixture
async def test_engine():
    """Создание тестового движка БД."""
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield engine

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)

    await engine.dispose()


@pytest.fixture
async def test_session(test_engine) -> AsyncGenerator[AsyncSession, None]:
    """Создание тестовой сессии БД."""
    async_session_factory = sessionmaker(
        test_engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autocommit=False,
        autoflush=False,
    )

    async with async_session_factory() as session:
        yield session


@pytest.fixture
def app() -> Litestar:
    """Создание тестового приложения."""
    return create_app()


@pytest.fixture
async def client(app: Litestar) -> AsyncGenerator[AsyncClient, None]:
    """Создание тестового HTTP клиента."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

