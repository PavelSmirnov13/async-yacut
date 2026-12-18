"""Константы проекта YaCut."""
from string import ascii_letters, digits

# Алфавит и параметры генерации коротких ID.
ALPHABET = ascii_letters + digits
SHORT_ID_LENGTH = 6
MAX_GENERATION_ATTEMPTS = 100

# Ограничения полей модели и форм.
MAX_URL_LENGTH = 2048
MAX_SHORT_LENGTH = 16

# Паттерн допустимых символов пользовательского short_id.
CUSTOM_ID_PATTERN = r'^[A-Za-z0-9]+$'

# Зарезервированные адреса, которые нельзя занимать.
RESERVED_IDS = {'files'}

# Тексты сообщений об ошибках.
MSG_EMPTY_BODY = 'Отсутствует тело запроса'
MSG_URL_REQUIRED = '"url" является обязательным полем!'
MSG_INVALID_CUSTOM_ID = 'Указано недопустимое имя для короткой ссылки'
MSG_SHORT_ID_EXISTS = 'Предложенный вариант короткой ссылки уже существует.'
MSG_NOT_FOUND = 'Указанный id не найден'
MSG_GENERATION_FAILED = 'Не удалось сгенерировать уникальный идентификатор'
