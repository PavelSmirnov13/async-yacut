"""Вспомогательные функции проекта YaCut."""
from yacut.models import URLMap


def get_unique_short_id():
    """Сгенерировать уникальный короткий идентификатор.

    Обёртка над URLMap.generate_short_id() — оставлена для совместимости
    с тестами, которые импортируют функцию из этого модуля.
    """
    return URLMap.generate_short_id()