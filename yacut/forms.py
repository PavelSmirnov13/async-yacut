"""Формы и валидаторы для пользовательского интерфейса YaCut."""
from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import (
    DataRequired,
    Length,
    Optional,
    Regexp,
    URL,
    ValidationError,
)

from yacut.constants import (
    CUSTOM_ID_PATTERN,
    MAX_SHORT_LENGTH,
    MAX_URL_LENGTH,
    MSG_SHORT_ID_EXISTS,
    RESERVED_IDS,
)
from yacut.models import URLMap


class URLForm(FlaskForm):
    """Форма главной страницы: длинная ссылка + опциональный short_id."""

    original_link = URLField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Некорректная ссылка'),
            Length(
                max=MAX_URL_LENGTH,
                message=f'Не более {MAX_URL_LENGTH} символов',
            ),
        ],
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=MAX_SHORT_LENGTH,
                message=f'Не более {MAX_SHORT_LENGTH} символов',
            ),
            Regexp(
                CUSTOM_ID_PATTERN,
                message=(
                    'Допустимы только латинские буквы и цифры'
                ),
            ),
        ],
    )
    submit = SubmitField('Создать')

    def validate_custom_id(self, field):
        """Проверить, что пользовательский short_id свободен."""
        if field.data and (
            field.data in RESERVED_IDS
            or URLMap.get_by_short(field.data) is not None
        ):
            raise ValidationError(MSG_SHORT_ID_EXISTS)


class FileUploadForm(FlaskForm):
    """Форма страницы /files: загрузка одного или нескольких файлов."""

    files = MultipleFileField(
        'Загрузите файлы',
        validators=[FileRequired(message='Выберите хотя бы один файл')],
    )
    submit = SubmitField('Загрузить')
