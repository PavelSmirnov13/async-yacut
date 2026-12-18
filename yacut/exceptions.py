"""Кастомные исключения проекта YaCut."""


class ShortIDExistsError(Exception):
    """Короткий идентификатор уже занят."""


class InvalidCustomIDError(Exception):
    """Пользовательский идентификатор недопустим."""


class ShortIDGenerationError(Exception):
    """Не удалось сгенерировать уникальный идентификатор."""
