"""Value Object для пароля."""

from dataclasses import dataclass

from src.domain.exceptions import InvalidPasswordError


@dataclass(frozen=True)
class Password:
    """
    Value Object для представления пароля.

    Обеспечивает валидацию пароля при создании.
    """

    value: str
    min_length: int = 8

    def __post_init__(self) -> None:
        """Валидация пароля после инициализации."""
        self._validate()

    def _validate(self) -> None:
        """
        Валидация пароля.

        Raises:
            InvalidPasswordError: Если пароль не соответствует требованиям
        """
        if not self.value:
            raise InvalidPasswordError("Пароль не может быть пустым")

        if len(self.value) < self.min_length:
            raise InvalidPasswordError(
                f"Пароль должен содержать минимум {self.min_length} символов"
            )

        if not any(c.isdigit() for c in self.value):
            raise InvalidPasswordError("Пароль должен содержать хотя бы одну цифру")

        if not any(c.isalpha() for c in self.value):
            raise InvalidPasswordError("Пароль должен содержать хотя бы одну букву")

    def __str__(self) -> str:
        """Скрытое представление пароля."""
        return "********"

