Online School (LMS Backend)

Бэкенд-сервер для платформы онлайн-обучения (LMS), реализованный на Django и Django REST Framework. Приложение предоставляет REST API для управления курсами, уроками, профилями пользователей и историей платежей с поддержкой фильтрации и сортировки.

Технологический стек

• Python 3.12+
• Django 6.x
• Django REST Framework
• django-filter (фильтрация и сортировка данных)
• python-dotenv (управление переменными окружения)
• Pillow (работа с изображениями)
• PostgreSQL (база данных)

Установка и запуск проекта

1. Клонируйте репозиторий и перейдите в директорию проекта:bash
git clone https://github.com/prudnikovsemen-beep/Online_school.git
cd Online_school
Используйте код с осторожностью.
2. Создайте и активируйте виртуальное окружение:
	• Для Windows (PowerShell):powershell
python -m venv env
.\env\Scripts\Activate.ps1
Используйте код с осторожностью.
	• Для Linux / macOS:bash
python3 -m venv env
source env/bin/activate
Используйте код с осторожностью.
3. Установите зависимости:bash
pip install -r requirements.txt
Используйте код с осторожностью.
4. Настройте переменные окружения:
Создайте в корне проекта файл .env на основе шаблона .env.sample и укажите параметры подключения к PostgreSQL и SECRET_KEY.
5. Примените миграции базы данных:bash
python manage.py migrate
Используйте код с осторожностью.
6. Заполните базу тестовыми платежами и создайте суперпользователя (при необходимости):bash
python manage.py fill_payments
python manage.py createsuperuser
Используйте код с осторожностью.
7. Запустите сервер разработки:bash
python manage.py runserver
Используйте код с осторожностью.
Сервер будет доступен по адресу: http://127.0.0.1:8000/

Основные эндпоинты API


Курсы (ViewSet)

• GET /courses/ — список всех курсов (включает количество уроков lessons_count и вложенный список уроков lessons)
• POST /courses/ — создание нового курса
• GET /courses/<id>/ — детальная информация о курсе с количеством и списком уроков
• PUT /courses/<id>/ / PATCH /courses/<id>/ — обновление курса
• DELETE /courses/<id>/ — удаление курса

Уроки (Generics)

• GET /lessons/ — список всех уроков
• POST /lessons/create/ — создание нового урока
• GET /lessons/<id>/ — детальная информация об уроке
• PUT /lessons/<id>/update/ / PATCH /lessons/<id>/update/ — редактирование урока
• DELETE /lessons/<id>/delete/ — удаление урока

Пользователи и платежи (Generics)

• GET /users/<id>/ — просмотр профиля пользователя (включает вложенную историю платежей payments)
• PUT /users/update/<id>/ / PATCH /users/update/<id>/ — редактирование профиля пользователя
• GET /users/payments/ — список всех платежей с поддержкой фильтрации и сортировки:
	• ?paid_course=<id> — фильтрация по оплаченному курсу
	• ?paid_lesson=<id> — фильтрация по оплаченному уроку
	• ?payment_method=cash|transfer — фильтрация по способу оплаты (cash — наличные, transfer — перевод на счет)
	• ?ordering=payment_date / ?ordering=-payment_date — сортировка по дате оплаты (по возрастанию или убыванию)