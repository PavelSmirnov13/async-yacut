"""Вспомогательные функции проекта YaCut."""
import random

from yacut.constants import ALPHABET, SHORT_ID_LENGTH
from yacut.models import URLMap


def get_unique_short_id() -> str:
    """Сгенерировать уникальный короткий идентификатор.

    Алгоритм:
    1. Случайно выбрать SHORT_ID_LENGTH символов из ALPHABET.
    2. Проверить, что такого short ещё нет в таблице URLMap.
    3. Если занят — повторить генерацию.

    Возвращает:
        str: короткий идентификатор, которого нет в базе.
    """
    while True:
        short = ''.join(random.choices(ALPHABET, k=SHORT_ID_LENGTH))
        if not URLMap.query.filter_by(short=short).first():
            return short