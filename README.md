# hotel-booking-service
Простой REST-сервис для управления номерами отелей и бронированиями.

Стек проекта:
Python, Django, Django,REST Framework, PostgreSQL, Poetry, Docker + Docker Compose, pytest, Ruff + pre-commit, pydantic-settings.

Сервис позволяет создавать и удалять номера (вместе с бронями), получать список номеров, сортировать по цене и дате создания.
Создавать бронь номера, удаления брони, получение списка броней номера, сортировка по дате начала.

Клонировать репозиторий:
git clone hotel-booking-service
cd hotel-booking-service

Установить зависимости:
poetry install

Создать env файл:
cp .env.example .env

Заполнить переменные:
POSTGRES_DB=hotel
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432

Создать базу данных:
psql -U postgres -c "CREATE DATABASE hotel;"

Применить миграции:
poetry run python manage.py migrate

Запустить сервис:
poetry run python manage.py runserver

Сервис будет доступен:
http://127.0.0.1:8000


Запуск через Docker.
cp .env.example .env
docker compose up --build

Тестирование
poetry run pytest

Линтеры и форматирование
Запуск Ruff:
poetry run ruff check .

Форматирование
poetry run ruff format .

Pre-commit:
poetry run pre-commit install

Проверка перед коммитом:
poetry run pre-commit run --all-files

Создать номер:
curl -X POST http://localhost:8000/rooms/create \
-H "Content-Type: application/json" \
-d '{"description": "Deluxe", "price": 100}'

Список номеров:
curl http://localhost:8000/rooms/list

Создать бронь:
curl -X POST http://localhost:8000/bookings/create \
-H "Content-Type: application/json" \
-d '{"room_id": 1, "date_start": "2024-01-01", "date_end": "2024-01-05"}'

Список броней:
curl http://localhost:8000/bookings/list?room_id=1

Проект использует pydantic-settings.
Конфигурация хранится в .env.
Шаблон:
.env.example
