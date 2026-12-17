"""API проекта YaCut: создание короткой ссылки и получение оригинала."""
from http import HTTPStatus

from flask import Blueprint, jsonify, request, url_for

from yacut import db
from yacut.constants import (
    MAX_CUSTOM_ID_LENGTH,
    MSG_EMPTY_BODY,
    MSG_INVALID_CUSTOM_ID,
    MSG_NOT_FOUND,
    MSG_SHORT_ID_EXISTS,
    MSG_URL_REQUIRED,
    RESERVED_IDS,
)
from yacut.models import URLMap
from yacut.utils import get_unique_short_id

bp = Blueprint('api', __name__, url_prefix='/api')


def _is_valid_custom_id(custom_id: str) -> bool:
    """Проверить, что custom_id состоит только из латинских букв и цифр."""
    return custom_id.isalnum() and custom_id.isascii()


@bp.route('/id/', methods=['POST'])
def create_short_link():
    """POST /api/id/ — создать новую короткую ссылку."""
    data = request.get_json(silent=True)
    if data is None:
        return (
            jsonify({'message': MSG_EMPTY_BODY}),
            HTTPStatus.BAD_REQUEST,
        )

    if 'url' not in data:
        return (
            jsonify({'message': MSG_URL_REQUIRED}),
            HTTPStatus.BAD_REQUEST,
        )

    original = data['url']
    custom = data.get('custom_id')

    if custom:
        if (
            not isinstance(custom, str)
            or len(custom) > MAX_CUSTOM_ID_LENGTH
            or not _is_valid_custom_id(custom)
        ):
            return (
                jsonify({'message': MSG_INVALID_CUSTOM_ID}),
                HTTPStatus.BAD_REQUEST,
            )
        if (
            custom in RESERVED_IDS
            or URLMap.query.filter_by(short=custom).first()
        ):
            return (
                jsonify({'message': MSG_SHORT_ID_EXISTS}),
                HTTPStatus.BAD_REQUEST,
            )
        short = custom
    else:
        short = get_unique_short_id()

    url_map = URLMap(original=original, short=short)
    db.session.add(url_map)
    db.session.commit()
    return (
        jsonify({
            'url': original,
            'short_link': url_for(
                'main.redirect_view', short=short, _external=True
            ),
        }),
        HTTPStatus.CREATED,
    )


@bp.route('/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """GET /api/id/<short_id>/ — получить оригинальную ссылку."""
    url_map = URLMap.query.filter_by(short=short_id).first()
    if not url_map:
        return (
            jsonify({'message': MSG_NOT_FOUND}),
            HTTPStatus.NOT_FOUND,
        )
    return jsonify({'url': url_map.original})
