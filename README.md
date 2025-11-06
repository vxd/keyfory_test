# Keyfory - REST API для управления пользователями

REST API на LiteStar с Clean Architecture для CRUD операций с пользователями.

**Стек:** LiteStar 2.x | PostgreSQL | Python 3.12 | Docker

## Быстрый старт

### С Docker (рекомендуется)

```bash
# Запустить приложение
docker-compose up -d

# Заполнить БД тестовыми данными
make seeds

# Протестировать все эндпоинты
make test-api

# API доступно: http://localhost:8000
# Swagger: http://localhost:8000/schema/swagger
```

### Локальная разработка

```bash
poetry install --with dev
docker-compose up -d postgres
poetry run alembic upgrade head
make run
```

## API Endpoints

| Метод  | Endpoint          | Описание                  |
|--------|-------------------|--------------------------|
| GET    | /api/users        | Список пользователей      |
| POST   | /api/users        | Создать пользователя      |
| GET    | /api/users/{id}   | Получить пользователя     |
| PUT    | /api/users/{id}   | Обновить пользователя     |
| DELETE | /api/users/{id}   | Удалить пользователя      |

## Тестирование

```bash
# Тесты API (bash)
make test-api

# Тесты API (python)
make test-api-py

# Unit тесты
make test

# С покрытием
make test-cov

# Линтер
make lint

# Проверка типов
make mypy
```

## Команды разработки

```bash
# Установить зависимости
make install
make dev

# Запустить приложение
make run

# Запустить Docker
make docker-up
make docker-down

# База данных
make docker-db-init
make seeds

# Форматирование кода
make format
make lint-fix

# Справка по всем командам
make help
```

## Документация

- README.md - основная информация

## Особенности

- Clean Architecture (Domain, Application, Infrastructure, Presentation)
- CRUD операции с валидацией
- Безопасное хранение паролей (bcrypt)
- Асинхронная работа с БД (asyncpg)
- Auto-документация (OpenAPI/Swagger)
- Миграции БД (Alembic)
- Полное покрытие тестами
- Линтеры и type hints (ruff, mypy)

## Архитектура

```
src/
├── domain/           # Бизнес-логика
├── application/      # Use cases
├── infrastructure/   # БД, безопасность
└── presentation/     # REST API
```

## Требования

- Python 3.12+
- PostgreSQL 16+
- Docker & Docker Compose

## Переменные окружения

```bash
ENVIRONMENT=development
LOG_LEVEL=INFO
DATABASE_URL=postgresql+asyncpg://user:password@postgres:5432/keyfory_db
```

Подробнее: `.env.example`

## Поддержка

- Проблемы: Используйте `make docker-logs`
- Тестирование: `make test-api`
- Все команды: `make help`

---

MIT License | Keyfory 2024
