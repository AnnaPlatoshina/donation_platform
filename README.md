🎗️ Donation Platform
Платформа для организации групповых денежных сборов с REST API на Django.

🚀 Возможности
✅ Создание групповых денежных сборов

✅ Пожертвования с автоматическим подсчетом сумм

✅ Категории сборов (день рождения, свадьба, лечение и др.)

✅ REST API с Swagger документацией

✅ Кэширование запросов через Redis

✅ Email уведомления при создании сборов и платежей

✅ Docker контейнеризация

✅ Генерация тестовых данных

📦 Технологический стек
Backend: Django 4.2 + Django REST Framework

Database: PostgreSQL

Cache: Redis

Documentation: Swagger/OpenAPI

Containerization: Docker + Docker Compose

🏗️ Архитектура
Модели данных
User - кастомная модель пользователя

Collect - групповой денежный сбор

Payment - платеж/пожертвование

Групповой сбор включает:
Автор сбора

Название и описание

Повод (8 категорий на выбор)

Целевая сумма (может быть бесконечной)

Текущая собранная сумма

Обложка-изображение

Дата завершения

Лента пожертвований

🛠️ Установка и запуск
1. Клонирование и настройка
bash
git clone <repository-url>
cd Donation_Platform
cp .env.example .env
# Отредактируйте .env файл при необходимости
2. Запуск через Docker
bash
# Сборка и запуск контейнеров
docker-compose up --build -d

# Выполнение миграций
docker-compose exec web python manage.py migrate

# Создание суперпользователя
docker-compose exec web python manage.py createsuperuser

# Наполнение тестовыми данными
docker-compose exec web python manage.py fill_mock_data
3. Доступ к приложению
API документация: http://localhost:8001/swagger/

Админ панель: http://localhost:8001/admin/

REST API: http://localhost:8001/api/v1/collects/

📡 API Endpoints
Сборы (Collects)
GET /api/v1/collects/ - список сборов

POST /api/v1/collects/ - создание сбора

GET /api/v1/collects/{id}/ - детали сбора

POST /api/v1/collects/{id}/donate/ - сделать пожертвование

Платежи (Payments)
GET /api/v1/payments/ - платежи текущего пользователя

POST /api/v1/payments/ - создание платежа

Аутентификация
POST /api/v1/auth/register/ - регистрация

GET /api/v1/auth/me/ - информация о текущем пользователе

🎯 Примеры использования
Создание сбора
http
POST /api/v1/collects/
Content-Type: application/json
Authorization: Token <your_token>

{
  "title": "На лечение ребенка",
  "occasion": "medical",
  "description": "Сбор средств на срочную операцию",
  "target_amount": 500000,
  "end_datetime": "2024-12-31T23:59:59"
}
Сделать пожертвование
http
POST /api/v1/collects/1/donate/
Content-Type: application/json
Authorization: Token <your_token>

{
  "amount": 5000,
  "is_paid": true
}
🔧 Management Commands
Наполнение тестовыми данными
bash
python manage.py fill_mock_data \
  --users 100 \
  --collects 50 \
  --payments 1000
⚙️ Конфигурация
Переменные окружения (.env)
env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

POSTGRES_DB=donation_db
POSTGRES_USER=donation_user
POSTGRES_PASSWORD=donation_pass
DB_HOST=db
DB_PORT=5432

REDIS_URL=redis://redis:6379/0

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
🐛 Troubleshooting
Порт уже занят
Измените порт в docker-compose.yml:

yaml
ports:
  - "8001:8000"  # вместо 8000:8000
Ошибки базы данных
bash
docker-compose down -v
docker-compose up --build -d
📊 Статус проекта
✅ Все требования выполнены:

3 основные сущности (User, Collect, Payment)

Полнофункциональный REST API

Документация Swagger

Docker контейнеризация

Кэширование GET запросов

Email уведомления

Генерация тестовых данных

📄 Лицензия
MIT License - смотрите файл LICENSE для деталей.

🤝 Contributing
Форкните репозиторий

Создайте feature branch

Commit ваши изменения

Push в branch

Создайте Pull Request