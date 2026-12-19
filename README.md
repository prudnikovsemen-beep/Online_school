# Online School (LMS Backend)

Бэкенд-сервер для платформы онлайн-обучения (LMS), реализованный на **Django** и **Django REST Framework**. Приложение предоставляет REST API для управления курсами, уроками и профилями пользователей.

## Технологический стек
* Python 3.12+
* Django 6.x
* Django REST Framework
* Pillow (работа с изображениями)
* PostgreSQL (база данных для разработки)

## Установка и запуск проекта

1. **Клонируйте репозиторий и перейдите в директорию проекта:**
   ```bash
   git clone https://github.com
   cd Online_school
   ```

2. **Создайте и активируйте виртуальное окружение:**
   * Для Windows (PowerShell):
     ```powershell
     python -m venv env
     .\env\Scripts\Activate.ps1
     ```
   * Для Linux / macOS:
     ```bash
     python3 -m venv env
     source env/bin/activate
     ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Примените миграции базы данных:**
   ```bash
   python manage.py migrate
   ```

5. **Создайте суперпользователя (при необходимости):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Запустите сервер разработки:**
   ```bash
   python manage.py runserver
   ```
   Сервер будет доступен по адресу: `http://127.0.0`

## Основные эндпоинты API

### Курсы (`ViewSet`)
* `GET /courses/` — список всех курсов
* `POST /courses/` — создание нового курса
* `GET /courses/<id>/` — детальная информация о курсе
* `PUT /courses/<id>/` / `PATCH /courses/<id>/` — обновление курса
* `DELETE /courses/<id>/` — удаление курса

### Уроки (`Generics`)
* `GET /lessons/` — список всех уроков
* `POST /lessons/create/` — создание нового урока
* `GET /lessons/<id>/` — детальная информация об уроке
* `PUT /lessons/<id>/update/` / `PATCH /lessons/<id>/update/` — редактирование урока
* `DELETE /lessons/<id>/delete/` — удаление урока

### Пользователи (`Generics`)
* `PUT /users/update/<id>/` / `PATCH /users/update/<id>/` — редактирование профиля пользователя
