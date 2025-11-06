.PHONY: help install dev run test lint format clean docker-up docker-down migrate seeds test-api test-api-py test-api-docker test-api-docker-py

help:  ## Показать справку
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install:  ## Установить зависимости
	poetry install

dev:  ## Установить зависимости для разработки
	poetry install --with dev

run:  ## Запустить приложение
	poetry run python -m granian --interface asgi --host 0.0.0.0 --port 8000 --reload src.main:create_app

test:  ## Запустить тесты
	poetry run pytest -v

test-cov:  ## Запустить тесты с покрытием
	poetry run pytest -v --cov=src --cov-report=html --cov-report=term

lint:  ## Проверить код линтером
	poetry run ruff check src/ tests/

lint-fix:  ## Исправить проблемы линтера
	poetry run ruff check --fix src/ tests/

format:  ## Форматировать код
	poetry run ruff format src/ tests/

mypy:  ## Проверить типы
	poetry run mypy src/

clean:  ## Очистить временные файлы
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage

docker-up:  ## Запустить Docker контейнеры
	docker-compose up -d

docker-down:  ## Остановить Docker контейнеры
	docker-compose down

docker-logs:  ## Показать логи Docker
	docker-compose logs -f

migrate-create:  ## Создать новую миграцию
	poetry run alembic revision --autogenerate -m "$(msg)"

migrate-up:  ## Применить миграции
	poetry run alembic upgrade head

migrate-down:  ## Откатить миграцию
	poetry run alembic downgrade -1

docker-db-init:  ## Инициализировать базу данных
	docker-compose up -d postgres
	@echo "Ожидание готовности PostgreSQL..."
	@until docker-compose exec postgres pg_isready -U $${POSTGRES_USER:-keyfory_user} -d $${POSTGRES_DB:-keyfory_db} > /dev/null 2>&1; do sleep 1; done
	@mkdir -p alembic/versions
	@touch alembic/versions/__init__.py
	@if [ -z "$$(ls -A alembic/versions/*.py 2>/dev/null | grep -v __init__)" ]; then \
		echo "Создание начальной миграции..."; \
		docker-compose run --rm app poetry run alembic revision --autogenerate -m "Initial migration" || true; \
	fi
	@echo "Применение миграций..."
	docker-compose run --rm app poetry run alembic upgrade head

seeds:  ## Заполнить базу данных тестовыми данными
	docker-compose exec app python -m scripts.seeds

test-api:  ## Протестировать все эндпоинты API (bash)
	bash scripts/test_api.sh

test-api-py:  ## Протестировать все эндпоинты API (python)
	python3 scripts/test_api.py

test-api-docker:  ## Протестировать API в Docker контейнере (bash)
	docker-compose exec app bash /app/scripts/test_api.sh

test-api-docker-py:  ## Протестировать API в Docker контейнере (python)
	docker-compose exec app python3 /app/scripts/test_api.py

