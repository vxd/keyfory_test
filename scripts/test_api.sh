#!/bin/bash
# -*- coding: utf-8 -*-

# Скрипт для тестирования всех эндпоинтов API
# Использование: ./scripts/test_api.sh [host] [port]

export LANG=C.UTF-8
export LC_ALL=C.UTF-8

# Конфигурация
HOST="${1:-localhost}"
PORT="${2:-8000}"
BASE_URL="http://${HOST}:${PORT}"
PASSED=0
FAILED=0

# Цвета
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Функция для вывода заголовка
print_header() {
    echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
}

# Функция для проверки статуса кода
check_status() {
    local test_name="$1"
    local status_code="$2"
    local expected_code="$3"
    local response="$4"

    if [ "$status_code" -eq "$expected_code" ]; then
        echo -e "${GREEN}[PASS] $test_name${NC}"
        response_preview=$(printf "%.100s" "$response")
        echo "   Status: $status_code, Response: ${response_preview}..."
        PASSED=$((PASSED + 1))
    else
        echo -e "${RED}[FAIL] $test_name${NC}"
        echo "   Expected: $expected_code, Got: $status_code"
        echo "   Response: $response"
        FAILED=$((FAILED + 1))
    fi
}

# Проверка доступности сервера
print_header "Проверка доступности сервера"
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)

if [ "$status" -eq 200 ]; then
    echo -e "${GREEN}[OK] Сервер доступен на $BASE_URL${NC}"
else
    echo -e "${RED}[ERROR] Сервер недоступен (статус: $status)${NC}"
    exit 1
fi

# ==================== CRUD ОПЕРАЦИИ ====================
print_header "1. CRUD ОПЕРАЦИИ"

# GET /api/users/ - Список всех пользователей
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /api/users/ - Получить список" "$status" 200 "$body"

# Получаем ID первого пользователя для последующих тестов
first_user_id=$(echo "$body" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data[0]['id'] if data else 0)" 2>/dev/null || echo 0)

# GET /api/users/{id} - Получить пользователя по ID
if [ "$first_user_id" -gt 0 ]; then
    response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/$first_user_id")
    status=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)
    check_status "GET /api/users/$first_user_id - Получить по ID" "$status" 200 "$body"
fi

# POST /api/users/ - Создать нового пользователя
create_response=$(curl -s -w "\n%{http_code}" -X POST "$BASE_URL/api/users/" \
    -H "Content-Type: application/json" \
    -d '{"name":"TestUser","surname":"TestSurname","password":"TestPass123"}')
status=$(echo "$create_response" | tail -n1)
body=$(echo "$create_response" | head -n-1)
check_status "POST /api/users/ - Создать пользователя" "$status" 201 "$body"

# Получаем ID созданного пользователя для обновления и удаления
new_user_id=$(echo "$body" | python3 -c "import sys, json; data = json.load(sys.stdin); print(data['id'])" 2>/dev/null || echo 0)

# PUT /api/users/{id} - Обновить пользователя
if [ "$new_user_id" -gt 0 ]; then
    response=$(curl -s -w "\n%{http_code}" -X PUT "$BASE_URL/api/users/$new_user_id" \
        -H "Content-Type: application/json" \
        -d '{"name":"UpdatedName","surname":"UpdatedSurname"}')
    status=$(echo "$response" | tail -n1)
    body=$(echo "$response" | head -n-1)
    check_status "PUT /api/users/$new_user_id - Обновить пользователя" "$status" 200 "$body"
fi

# DELETE /api/users/{id} - Удалить пользователя
if [ "$new_user_id" -gt 0 ]; then
    response=$(curl -s -w "\n%{http_code}" -X DELETE "$BASE_URL/api/users/$new_user_id")
    status=$(echo "$response" | tail -n1)
    check_status "DELETE /api/users/$new_user_id - Удалить пользователя" "$status" 204 "No Content"
fi

# ==================== ОБРАБОТКА ОШИБОК ====================
print_header "2. ОБРАБОТКА ОШИБОК"

# GET /api/users/999 - Несуществующий пользователь
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/999")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /api/users/999 - Несуществующий пользователь (404)" "$status" 404 "$body"

# PUT /api/users/999 - Обновление несуществующего пользователя
response=$(curl -s -w "\n%{http_code}" -X PUT "$BASE_URL/api/users/999" \
    -H "Content-Type: application/json" \
    -d '{"name":"Test"}')
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "PUT /api/users/999 - Обновление несуществующего (404)" "$status" 404 "$body"

# DELETE /api/users/999 - Удаление несуществующего пользователя
response=$(curl -s -w "\n%{http_code}" -X DELETE "$BASE_URL/api/users/999")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "DELETE /api/users/999 - Удаление несуществующего (404)" "$status" 404 "$body"

# ==================== ВАЛИДАЦИЯ ====================
print_header "3. ВАЛИДАЦИЯ ДАННЫХ"

# POST - Пароль слишком короткий
response=$(curl -s -w "\n%{http_code}" -X POST "$BASE_URL/api/users/" \
    -H "Content-Type: application/json" \
    -d '{"name":"Test","surname":"Test","password":"123"}')
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "POST - Пароль слишком короткий (400)" "$status" 400 "$body"

# POST - Отсутствует обязательное поле
response=$(curl -s -w "\n%{http_code}" -X POST "$BASE_URL/api/users/" \
    -H "Content-Type: application/json" \
    -d '{"name":"Test"}')
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "POST - Отсутствуют обязательные поля (400)" "$status" 400 "$body"

# POST - Имя слишком длинное
long_name=$(python3 -c "print('a' * 150)")
response=$(curl -s -w "\n%{http_code}" -X POST "$BASE_URL/api/users/" \
    -H "Content-Type: application/json" \
    -d "{\"name\":\"$long_name\",\"surname\":\"Test\",\"password\":\"TestPass123\"}")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "POST - Имя слишком длинное (400)" "$status" 400 "$body"

# ==================== ПАГИНАЦИЯ ====================
print_header "4. ПАГИНАЦИЯ"

# GET с пагинацией - skip
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/?skip=1&limit=2")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /api/users/?skip=1&limit=2 - Пагинация" "$status" 200 "$body"

# GET с пагинацией - limit
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/api/users/?limit=1")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /api/users/?limit=1 - Ограничение" "$status" 200 "$body"

# ==================== ДОКУМЕНТАЦИЯ API ====================
print_header "5. ДОКУМЕНТАЦИЯ API"

# GET /schema/openapi.json
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/schema/openapi.json")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /schema/openapi.json - OpenAPI схема" "$status" 200 "$body"

# GET /schema/swagger
response=$(curl -s -w "\n%{http_code}" "$BASE_URL/schema/swagger")
status=$(echo "$response" | tail -n1)
body=$(echo "$response" | head -n-1)
check_status "GET /schema/swagger - Swagger UI" "$status" 200 "$body"

# ==================== ИТОГИ ====================
print_header "ИТОГИ ТЕСТИРОВАНИЯ"

total=$((PASSED + FAILED))
percentage=$((PASSED * 100 / total))

echo -e "${GREEN}[OK] Пройдено: $PASSED/$total${NC}"
if [ "$FAILED" -gt 0 ]; then
    echo -e "${RED}[FAIL] Ошибок: $FAILED/$total${NC}"
else
    echo -e "${GREEN}[OK] Все тесты прошли успешно!${NC}"
fi
echo -e "Успешность: ${YELLOW}${percentage}%${NC}"

if [ "$FAILED" -eq 0 ]; then
    exit 0
else
    exit 1
fi
