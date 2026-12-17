"""Формы и валидаторы для пользовательского интерфейса YaCut."""
from flask_wtf import FlaskForm
from flask_wtf.file import FileRequired, MultipleFileField
from wtforms import StringField, SubmitField, URLField
from wtforms.validators import (
    DataRequired,
    Length,
    Optional,
    URL,
    ValidationError,
)

from yacut.constants import MAX_CUSTOM_ID_LENGTH, RESERVED_IDS
from yacut.models import URLMap


class URLForm(FlaskForm):
    """Форма главной страницы: длинная ссылка + опциональный short_id."""

    original_link = URLField(
        'Длинная ссылка',
        validators=[
            DataRequired(message='Обязательное поле'),
            URL(message='Некорректная ссылка'),
        ],
    )
    custom_id = StringField(
        'Ваш вариант короткой ссылки',
        validators=[
            Optional(),
            Length(
                max=MAX_CUSTOM_ID_LENGTH,
                message=f'Не более {MAX_CUSTOM_ID_LENGTH} символов',
            ),
        ],
    )
    submit = SubmitField('Создать')

    def validate_custom_id(self, field):
        """Проверить, что пользовательский short_id свободен."""
        if field.data and (
            field.data in RESERVED_IDS
            or URLMap.query.filter_by(short=field.data).first()
        ):
            raise ValidationError(
                'Предложенный вариант короткой ссылки уже существует.'
            )


class FileUploadForm(FlaskForm):
    """Форма страницы /files: загрузка одного или нескольких файлов."""

    files = MultipleFileField(
        'Загрузите файлы',
        validators=[FileRequired(message='Выберите хотя бы один файл')],
    )
    submit = SubmitField('Загрузить')
