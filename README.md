# Django-приложение «Список задач»

## Что реализовано

- создание задачи;
- просмотр списка задач;
- просмотр отдельной задачи;
- редактирование задачи;
- удаление задачи;
- фильтрация задач по статусу;
- валидация названия задачи, что оно не пустое

## Поля задачи

- название;
- описание;
- статус;
- дата создания.

## Стек

- Python
- Django 
- SQLite

## Структура проекта

- `spisok_zadach/` — настройки проекта;
- `houses/` — приложение с моделью, формами, представлениями, маршрутами и шаблонами.

## Установка и запуск

1. Перейдите в папку проекта:

```bash
cd spisok_zadach
```

2. Создайте и активируйте виртуальное окружение:

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Установите зависимости:

```bash
pip install -r requirements.txt
```

4. Выполните миграции:

```bash
python manage.py makemigrations
python manage.py migrate
```

5. Запустите сервер:

```bash
python manage.py runserver
```

6. Откройте в браузере:

```text
http://127.0.0.1:8000/
```