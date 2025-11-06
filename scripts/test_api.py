#!/usr/bin/env python3
"""
Скрипт для тестирования всех эндпоинтов API.
Использование: python scripts/test_api.py [host] [port]
"""

import sys
import json
import argparse
from typing import NamedTuple
from urllib.request import urlopen, Request
from urllib.error import HTTPError


class Color:
    """ANSI цвета для вывода."""

    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    YELLOW = "\033[1;33m"
    BLUE = "\033[0;34m"
    RESET = "\033[0m"


class TestResult(NamedTuple):
    """Результат теста."""

    name: str
    passed: bool
    expected_status: int
    actual_status: int
    message: str = ""


def print_header(title: str) -> None:
    """Выводит заголовок секции."""
    line = "━" * 62
    print(f"\n{Color.BLUE}{line}{Color.RESET}")
    print(f"{Color.BLUE}{title}{Color.RESET}")
    print(f"{Color.BLUE}{line}{Color.RESET}")


def make_request(
    method: str, url: str, data: dict | None = None, headers: dict | None = None
) -> tuple[int, str]:
    """Выполняет HTTP запрос."""
    headers = headers or {}
    headers["User-Agent"] = "TestScript/1.0"

    if data:
        headers["Content-Type"] = "application/json"
        body = json.dumps(data).encode("utf-8")
    else:
        body = None

    try:
        req = Request(url, data=body, headers=headers, method=method)
        with urlopen(req) as response:
            status = response.status
            content = response.read().decode("utf-8")
            return status, content
    except HTTPError as e:
        return e.code, e.read().decode("utf-8")


def test_crud_operations(base_url: str) -> list[TestResult]:
    """Тестирует CRUD операции."""
    results = []

    # GET /api/users/
    status, body = make_request("GET", f"{base_url}/api/users/")
    results.append(
        TestResult(
            "GET /api/users/ - Список пользователей",
            status == 200,
            200,
            status,
        )
    )

    users = json.loads(body) if status == 200 else []
    first_user_id = users[0]["id"] if users else 0

    # GET /api/users/{id}
    if first_user_id > 0:
        status, body = make_request("GET", f"{base_url}/api/users/{first_user_id}")
        results.append(
            TestResult(
                f"GET /api/users/{first_user_id} - Получить по ID",
                status == 200,
                200,
                status,
            )
        )

    # POST /api/users/
    status, body = make_request(
        "POST",
        f"{base_url}/api/users/",
        data={
            "name": "TestUser",
            "surname": "TestSurname",
            "password": "TestPass123",
        },
    )
    results.append(
        TestResult(
            "POST /api/users/ - Создать пользователя",
            status == 201,
            201,
            status,
        )
    )

    new_user = json.loads(body) if status == 201 else {}
    new_user_id = new_user.get("id", 0)

    # PUT /api/users/{id}
    if new_user_id > 0:
        status, body = make_request(
            "PUT",
            f"{base_url}/api/users/{new_user_id}",
            data={"name": "UpdatedName", "surname": "UpdatedSurname"},
        )
        results.append(
            TestResult(
                f"PUT /api/users/{new_user_id} - Обновить пользователя",
                status == 200,
                200,
                status,
            )
        )

    # DELETE /api/users/{id}
    if new_user_id > 0:
        status, body = make_request("DELETE", f"{base_url}/api/users/{new_user_id}")
        results.append(
            TestResult(
                f"DELETE /api/users/{new_user_id} - Удалить пользователя",
                status == 204,
                204,
                status,
            )
        )

    return results


def test_error_handling(base_url: str) -> list[TestResult]:
    """Тестирует обработку ошибок."""
    results = []

    # GET /api/users/999
    status, body = make_request("GET", f"{base_url}/api/users/999")
    results.append(
        TestResult(
            "GET /api/users/999 - Несуществующий пользователь",
            status == 404,
            404,
            status,
        )
    )

    # PUT /api/users/999
    status, body = make_request(
        "PUT", f"{base_url}/api/users/999", data={"name": "Test"}
    )
    results.append(
        TestResult(
            "PUT /api/users/999 - Обновление несуществующего",
            status == 404,
            404,
            status,
        )
    )

    # DELETE /api/users/999
    status, body = make_request("DELETE", f"{base_url}/api/users/999")
    results.append(
        TestResult(
            "DELETE /api/users/999 - Удаление несуществующего",
            status == 404,
            404,
            status,
        )
    )

    return results


def test_validation(base_url: str) -> list[TestResult]:
    """Тестирует валидацию данных."""
    results = []

    # Пароль слишком короткий
    status, body = make_request(
        "POST",
        f"{base_url}/api/users/",
        data={"name": "Test", "surname": "Test", "password": "123"},
    )
    results.append(
        TestResult(
            "POST - Пароль слишком короткий",
            status == 400,
            400,
            status,
        )
    )

    # Отсутствуют обязательные поля
    status, body = make_request(
        "POST", f"{base_url}/api/users/", data={"name": "Test"}
    )
    results.append(
        TestResult(
            "POST - Отсутствуют обязательные поля",
            status == 400,
            400,
            status,
        )
    )

    return results


def test_pagination(base_url: str) -> list[TestResult]:
    """Тестирует пагинацию."""
    results = []

    # skip и limit
    status, body = make_request("GET", f"{base_url}/api/users/?skip=1&limit=2")
    results.append(
        TestResult(
            "GET /api/users/?skip=1&limit=2 - Пагинация",
            status == 200,
            200,
            status,
        )
    )

    # limit
    status, body = make_request("GET", f"{base_url}/api/users/?limit=1")
    results.append(
        TestResult(
            "GET /api/users/?limit=1 - Ограничение",
            status == 200,
            200,
            status,
        )
    )

    return results


def test_documentation(base_url: str) -> list[TestResult]:
    """Тестирует документацию API."""
    results = []

    # OpenAPI JSON
    status, body = make_request("GET", f"{base_url}/schema/openapi.json")
    results.append(
        TestResult(
            "GET /schema/openapi.json - OpenAPI схема",
            status == 200,
            200,
            status,
        )
    )

    # Swagger UI
    status, body = make_request("GET", f"{base_url}/schema/swagger")
    results.append(
        TestResult(
            "GET /schema/swagger - Swagger UI",
            status == 200,
            200,
            status,
        )
    )

    return results


def print_results(results: list[TestResult]) -> tuple[int, int]:
    """Выводит результаты тестов."""
    passed = 0
    failed = 0

    for result in results:
        if result.passed:
            print(f"{Color.GREEN}[PASS] {result.name}{Color.RESET}")
            passed += 1
        else:
            print(f"{Color.RED}[FAIL] {result.name}{Color.RESET}")
            print(
                f"   Expected: {result.expected_status}, Got: {result.actual_status}"
            )
            if result.message:
                print(f"   {result.message}")
            failed += 1

    return passed, failed


def main() -> None:
    """Основная функция."""
    parser = argparse.ArgumentParser(
        description="Тестирование всех эндпоинтов API",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--host", default="localhost", help="Хост API")
    parser.add_argument("--port", type=int, default=8000, help="Порт API")

    args = parser.parse_args()
    base_url = f"http://{args.host}:{args.port}"

    # Проверка доступности
    print_header("Проверка доступности сервера")
    try:
        status, _ = make_request("GET", f"{base_url}/api/users/")
        print(f"{Color.GREEN}[OK] Сервер доступен на {base_url}{Color.RESET}")
    except Exception as e:
        print(f"{Color.RED}[ERROR] Сервер недоступен: {e}{Color.RESET}")
        sys.exit(1)

    # Запуск тестов
    all_results = []

    print_header("1. CRUD ОПЕРАЦИИ")
    results = test_crud_operations(base_url)
    all_results.extend(results)
    passed, failed = print_results(results)

    print_header("2. ОБРАБОТКА ОШИБОК")
    results = test_error_handling(base_url)
    all_results.extend(results)
    p, f = print_results(results)
    passed += p
    failed += f

    print_header("3. ВАЛИДАЦИЯ ДАННЫХ")
    results = test_validation(base_url)
    all_results.extend(results)
    p, f = print_results(results)
    passed += p
    failed += f

    print_header("4. ПАГИНАЦИЯ")
    results = test_pagination(base_url)
    all_results.extend(results)
    p, f = print_results(results)
    passed += p
    failed += f

    print_header("5. ДОКУМЕНТАЦИЯ API")
    results = test_documentation(base_url)
    all_results.extend(results)
    p, f = print_results(results)
    passed += p
    failed += f

    # Итоги
    print_header("ИТОГИ ТЕСТИРОВАНИЯ")
    total = passed + failed
    percentage = (passed / total * 100) if total > 0 else 0

    print(f"{Color.GREEN}[OK] Пройдено: {passed}/{total}{Color.RESET}")
    if failed > 0:
        print(f"{Color.RED}[FAIL] Ошибок: {failed}/{total}{Color.RESET}")
    else:
        print(f"{Color.GREEN}[OK] Все тесты прошли успешно!{Color.RESET}")
    print(f"Успешность: {Color.YELLOW}{percentage:.1f}%{Color.RESET}")

    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()

