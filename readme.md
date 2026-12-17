# YaCut

Сервис укорачивания ссылок. Позволяет создавать короткие ссылки
для длинных URL, а также загружать файлы на Яндекс.Диск и получать
короткие ссылки для их скачивания.

## Возможности

- Генерация коротких ссылок (автоматически или пользовательский вариант).
- API для создания и получения коротких ссылок.
- Загрузка файлов на Яндекс.Диск через асинхронные запросы (aiohttp).
- Редирект по короткой ссылке на оригинальный URL или скачивание файла.

## Стек

- Python 3.12
- Flask 3.0, Flask-SQLAlchemy 3.1, Flask-Migrate 4.0, Flask-WTF 1.2
- SQLAlchemy 2.0, SQLite (dev)
- aiohttp 3.9
- pytest, flake8

## Развёртывание

1. Клонировать репозиторий и перейти в него:

   ```bash
   git clone <url>
   cd async-yacut
   ```

2. Создать и активировать виртуальное окружение:

   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux/macOS
   venv\Scripts\activate      # Windows
   ```

3. Установить зависимости:

   ```bash
   pip install -r requirements.txt
   ```

4. Создать файл `.env` в корне проекта:

   ```
   DATABASE_URI=sqlite:///db.sqlite3
   SECRET_KEY=your_secret_key
   DISK_TOKEN=your_yandex_disk_oauth_token
   ```

5. Применить миграции:

   ```bash
   flask db upgrade
   ```

6. Запустить сервер:

   ```bash
   flask run
   ```

## Автор

Pavel Smirnov