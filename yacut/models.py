"""Модель URLMap и методы работы с ней (микро-ORM)."""
import random
from datetime import datetime

from flask import url_for

from yacut import db
from yacut.constants import (
    ALPHABET,
    MAX_GENERATION_ATTEMPTS,
    MAX_SHORT_LENGTH,
    MAX_URL_LENGTH,
    MSG_GENERATION_FAILED,
    MSG_INVALID_CUSTOM_ID,
    MSG_SHORT_ID_EXISTS,
    RESERVED_IDS,
    SHORT_ID_LENGTH,
)


class ShortIDExistsError(Exception):
    """Короткий идентификатор уже занят."""


class InvalidCustomIDError(Exception):
    """Пользовательский идентификатор недопустим."""


class URLMap(db.Model):
    """Связь длинной ссылки с коротким идентификатором."""

    id = db.Column(db.Integer, primary_key=True)
    original = db.Column(
        db.String(MAX_URL_LENGTH), nullable=False
    )
    short = db.Column(
        db.String(MAX_SHORT_LENGTH),
        unique=True,
        nullable=False,
        index=True,
    )
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    @staticmethod
    def get_by_short(short):
        """Найти запись по короткому идентификатору."""
        return URLMap.query.filter_by(short=short).first()

    @staticmethod
    def get_or_404(short):
        """Найти запись по short или вернуть 404."""
        return URLMap.query.filter_by(short=short).first_or_404()

    @staticmethod
    def is_valid_custom_id(custom_id):
        """Проверить, что custom_id допустим: буквы/цифры, длина."""
        return (
            isinstance(custom_id, str)
            and 0 < len(custom_id) <= MAX_SHORT_LENGTH
            and custom_id.isalnum()
            and custom_id.isascii()
        )

    @staticmethod
    def generate_short_id():
        """Сгенерировать уникальный короткий идентификатор."""
        for _ in range(MAX_GENERATION_ATTEMPTS):
            short = ''.join(
                random.choices(ALPHABET, k=SHORT_ID_LENGTH)
            )
            if URLMap.get_by_short(short) is None:
                return short
        raise RuntimeError(MSG_GENERATION_FAILED)

    @staticmethod
    def create(original, custom_id=None):
        """Создать и сохранить запись URLMap.

        Если custom_id задан — проверить его допустимость и занятость.
        Если не задан — сгенерировать short автоматически.
        При проблемах бросает ShortIDExistsError или
        InvalidCustomIDError.
        """
        if custom_id:
            if not URLMap.is_valid_custom_id(custom_id):
                raise InvalidCustomIDError(MSG_INVALID_CUSTOM_ID)
            if (
                custom_id in RESERVED_IDS
                or URLMap.get_by_short(custom_id) is not None
            ):
                raise ShortIDExistsError(MSG_SHORT_ID_EXISTS)
            short = custom_id
        else:
            short = URLMap.generate_short_id()

        url_map = URLMap(original=original, short=short)
        db.session.add(url_map)
        db.session.commit()
        return url_map

    def get_short_url(self):
        """Вернуть полный URL короткой ссылки."""
        return url_for(
            'main.redirect_view', short=self.short, _external=True
        )

    def to_dict(self):
        """Вернуть словарь для API-ответа."""
        return {
            'url': self.original,
            'short_link': self.get_short_url(),
        }
