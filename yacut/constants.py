from string import ascii_letters, digits

ALPHABET = ascii_letters + digits
SHORT_ID_LENGTH = 6
MAX_GENERATION_ATTEMPTS = 100

MAX_URL_LENGTH = 2048
MAX_SHORT_LENGTH = 16

RESERVED_IDS = {'files'}

MSG_EMPTY_BODY = 'Отсутствует тело запроса'
MSG_URL_REQUIRED = '"url" является обязательным полем!'
MSG_INVALID_CUSTOM_ID = 'Указано недопустимое имя для короткой ссылки'
MSG_SHORT_ID_EXISTS = 'Предложенный вариант короткой ссылки уже существует.'
MSG_NOT_FOUND = 'Указанный id не найден'
MSG_GENERATION_FAILED = 'Не удалось сгенерировать уникальный идентификатор'