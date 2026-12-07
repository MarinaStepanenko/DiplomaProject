# Платформа для самообучения студентов

Дипломный проект: бэкенд-платформа для управления курсами, материалами и тестами, разработанная на Django и Django REST Framework (DRF).

## 🌐 Живая демонстрация

- Swagger: <http://81.26.181.29:8001/api/docs/>
- API: <http://81.26.181.29:8001/api/>

> Демо развёрнуто на виртуальной машине: Ubuntu, Docker, PostgreSQL, Gunicorn.
> Демо-доступ: логин `demo`, пароль `Demo12345`.

## 🛠 Стек технологий

- **Python 3.14**
- **Django** + **Django REST Framework**
- **PostgreSQL** (база данных)
- **Simple JWT** (аутентификация)
- **drf-spectacular** (Swagger-документация)
- **Poetry** (управление зависимостями)

## 🚀 Как запустить проект локально

### Шаг 1. Клонируйте репозиторий

```bash
git clone <ссылка_на_ваш_репозиторий>
cd DiplomaProject
```

### Шаг 2. Установите зависимости через Poetry

```bash
poetry install
```

### Шаг 3. Создайте файл `.env`

В корне проекта лежит файл `.env.example` — он показывает, какие переменные окружения нужны для запуска, **без реальных паролей**. Это хорошая практика: преподаватель (или вы на другом компьютере) сразу видит, что нужно заполнить.

Содержимое `.env.example`:

```env
SECRET_KEY=your-secret-key-here
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=your-db-password
DB_HOST=localhost
DB_PORT=5432
```

Скопируйте его в `.env` и заполните своими данными:

```bash
cp .env.example .env
```

```env
SECRET_KEY=ваш_секретный_ключ
DB_NAME=postgres
DB_USER=postgres
DB_PASSWORD=ваш_пароль
DB_HOST=localhost
DB_PORT=5432
```

### Шаг 4. Примените миграции

```bash
poetry run python manage.py migrate
```

### Шаг 5. Запустите сервер

```bash
poetry run python manage.py runserver
```

## 📡 Документация API (Swagger)

После запуска сервера документация доступна по адресу:

<http://127.0.0.1:8001/api/docs/>

## 🧪 Запуск тестов

```bash
poetry run python manage.py test
```

## 👥 Роли пользователей

- **Администратор** — полный доступ к админке и API.
- **Преподаватель** — может создавать и редактировать свои курсы и материалы.
- **Студент** — может только просматривать материалы и проходить тесты.

## ☁️ Деплой

Проект подготовлен к запуску в Docker и разворачивается на Render по `render.yaml`:

1. Подключите репозиторий в Render.
2. New → Blueprint → выберите репозиторий.
3. Render создаст web-сервис и PostgreSQL и сам подставит `DATABASE_URL`.

Переменные окружения: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `DB_SSL=True`.

