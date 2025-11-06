"""Тесты для Value Object Password."""

import pytest

from src.domain.exceptions import InvalidPasswordError
from src.domain.value_objects import Password


def test_valid_password():
    """Тест валидного пароля."""
    password = Password("SecurePass123")
    assert password.value == "SecurePass123"


def test_password_too_short():
    """Тест слишком короткого пароля."""
    with pytest.raises(InvalidPasswordError, match="минимум 8 символов"):
        Password("short1")


def test_password_no_digits():
    """Тест пароля без цифр."""
    with pytest.raises(InvalidPasswordError, match="хотя бы одну цифру"):
        Password("NoDigitsHere")


def test_password_no_letters():
    """Тест пароля без букв."""
    with pytest.raises(InvalidPasswordError, match="хотя бы одну букву"):
        Password("12345678")


def test_empty_password():
    """Тест пустого пароля."""
    with pytest.raises(InvalidPasswordError, match="не может быть пустым"):
        Password("")


def test_password_string_representation():
    """Тест строкового представления пароля."""
    password = Password("SecurePass123")
    assert str(password) == "********"

