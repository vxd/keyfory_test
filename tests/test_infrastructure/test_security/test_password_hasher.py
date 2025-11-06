"""Тесты для сервиса хеширования паролей."""

from src.infrastructure.security import PasswordHasher


def test_password_hashing():
    """Тест хеширования пароля."""
    hasher = PasswordHasher()
    password = "SecurePass123"

    password_hash = hasher.hash(password)

    assert password_hash != password
    assert len(password_hash) > 0


def test_password_verification():
    """Тест проверки пароля."""
    hasher = PasswordHasher()
    password = "SecurePass123"

    password_hash = hasher.hash(password)

    assert hasher.verify(password, password_hash) is True
    assert hasher.verify("WrongPassword123", password_hash) is False


def test_different_hashes_for_same_password():
    """Тест генерации разных хешей для одного пароля."""
    hasher = PasswordHasher()
    password = "SecurePass123"

    hash1 = hasher.hash(password)
    hash2 = hasher.hash(password)

    # Хеши должны быть разными (из-за salt)
    assert hash1 != hash2

    # Но оба должны проверяться успешно
    assert hasher.verify(password, hash1) is True
    assert hasher.verify(password, hash2) is True

