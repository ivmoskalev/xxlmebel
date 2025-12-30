# Furniture Store API

REST API для мебельного магазина на FastAPI + PostgreSQL.

## Быстрый старт

```bash
# Копируем конфигурацию
cp .env.example .env

# Запускаем через Docker Compose
docker-compose up --build
```

API будет доступен по адресу: http://localhost:8000

Документация Swagger UI: http://localhost:8000/docs

MailHog Web UI (для просмотра email): http://localhost:8025

## API Endpoints

### Мебель

| Метод | Endpoint | Описание |
|-------|----------|----------|
| GET | `/furniture/` | Список всей мебели |
| GET | `/furniture/?category=table` | Фильтрация по категории |
| GET | `/furniture/{id}/` | Информация о товаре |

### Заказы

| Метод | Endpoint | Описание |
|-------|----------|----------|
| POST | `/orders/` | Создание заказа |
| GET | `/orders/?email=user@example.com` | Заказы по email |

### Примеры запросов

**Создание заказа:**
```bash
curl -X POST http://localhost:8000/orders/ \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "furniture_ids": [1, 2]}'
```

**Получение заказов:**
```bash
curl "http://localhost:8000/orders/?email=user@example.com"
```

## Переменные окружения

| Переменная | Описание | По умолчанию |
|------------|----------|--------------|
| POSTGRES_USER | Пользователь БД | furniture |
| POSTGRES_PASSWORD | Пароль БД | furniture123 |
| POSTGRES_DB | Имя БД | furniture_db |
| POSTGRES_SERVER | Хост БД | localhost (db в Docker) |
| POSTGRES_PORT | Порт БД | 5432 |

## Локальная разработка

```bash
# Создаем виртуальное окружение
uv venv
source .venv/bin/activate

# Устанавливаем зависимости с dev tools
uv pip install -e ".[dev]"

# Запускаем PostgreSQL (или используем docker-compose up db)
# Применяем миграции
alembic upgrade head

# Запускаем сервер
uvicorn app.main:app --reload
```

## Linting и форматирование

Проект использует [Ruff](https://docs.astral.sh/ruff/) для линтирования и форматирования кода.

```bash
# Проверить код
ruff check app/

# Автоматически исправить проблемы
ruff check --fix app/

# Форматировать код
ruff format app/
```

## Type Checking

Проект использует [Pyright](https://github.com/microsoft/pyright) для проверки типов в strict режиме.

```bash
# Проверить типы
pyright app/
```

## Логирование

Проект настроен с полным логированием всех HTTP-запросов и важных операций.

**Логи сохраняются в:**
- `logs/app.log` - файл с логами
- Консоль (stdout) - для Docker

**Что логируется:**
- Все HTTP-запросы (метод, путь, статус, длительность)
- Создание и получение заказов
- Ошибки и предупреждения
- Старт и завершение приложения

**Пример логов:**
```
2025-12-30 10:15:23 - app.main - INFO - Furniture Store API starting up
2025-12-30 10:15:30 - app.middleware - INFO - Request started: POST /orders/ - Client: 172.18.0.1
2025-12-30 10:15:30 - app.routers.orders - INFO - Creating order for user@example.com with 2 items
2025-12-30 10:15:30 - app.routers.orders - INFO - Order 1 created successfully for user@example.com (total: 330.00)
2025-12-30 10:15:30 - app.middleware - INFO - Request completed: POST /orders/ - Status: 201 - Duration: 0.042s
```

## Email-уведомления

Проект автоматически отправляет email-подтверждения при создании заказа.

**MailHog для тестирования:**
- MailHog - локальный SMTP-сервер для перехвата и просмотра email
- Web UI: http://localhost:8025
- SMTP порт: 1025

**Что отправляется:**
- Подтверждение заказа с номером
- Список всех заказанных товаров с ценами
- Общая сумма заказа
- Красиво оформленное HTML-письмо

**Настройка:**
```bash
# В .env или переменных окружения
SMTP_HOST=mailhog          # Хост SMTP-сервера
SMTP_PORT=1025             # Порт SMTP-сервера
SMTP_FROM_EMAIL=noreply@furniture-store.local
```

**Просмотр отправленных писем:**
1. Откройте http://localhost:8025 в браузере
2. Создайте заказ через API
3. Письмо появится в MailHog Web UI

**Примечание:** Ошибки отправки email не блокируют создание заказа - они только логируются.
