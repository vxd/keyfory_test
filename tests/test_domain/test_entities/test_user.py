"""Тесты для доменной сущности User."""

from datetime import datetime

import pytest

from src.domain.entities import User


def test_user_creation():
    """Тест создания пользователя."""
    now = datetime.utcnow()
    user = User(
        id=1,
        name="Иван",
        surname="Иванов",
        password_hash="hashed_password",
        created_at=now,
        updated_at=now,
    )

    assert user.id == 1
    assert user.name == "Иван"
    assert user.surname == "Иванов"
    assert user.password_hash == "hashed_password"
    assert user.created_at == now
    assert user.updated_at == now


def test_user_update_info():
    """Тест обновления информации о пользователе."""
    now = datetime.utcnow()
    user = User(
        id=1,
        name="Иван",
        surname="Иванов",
        password_hash="hashed_password",
        created_at=now,
        updated_at=now,
    )

    user.update_info(name="Петр", surname="Петров")

    assert user.name == "Петр"
    assert user.surname == "Петров"
    assert user.updated_at > now


def test_user_update_password():
    """Тест обновления пароля пользователя."""
    now = datetime.utcnow()
    user = User(
        id=1,
        name="Иван",
        surname="Иванов",
        password_hash="old_hash",
        created_at=now,
        updated_at=now,
    )

    user.update_password("new_hash")

    assert user.password_hash == "new_hash"
    assert user.updated_at > now


def test_user_equality():
    """Тест сравнения пользователей."""
    now = datetime.utcnow()
    user1 = User(
        id=1,
        name="Иван",
        surname="Иванов",
        password_hash="hash",
        created_at=now,
        updated_at=now,
    )
    user2 = User(
        id=1,
        name="Петр",
        surname="Петров",
        password_hash="hash",
        created_at=now,
        updated_at=now,
    )
    user3 = User(
        id=2,
        name="Иван",
        surname="Иванов",
        password_hash="hash",
        created_at=now,
        updated_at=now,
    )

    assert user1 == user2  # Одинаковые ID
    assert user1 != user3  # Разные ID

