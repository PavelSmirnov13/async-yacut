"""API проекта YaCut: создание короткой ссылки и получение оригинала."""
from http import HTTPStatus

from flask import Blueprint, jsonify, request

from yacut.constants import (
    MSG_EMPTY_BODY,
    MSG_NOT_FOUND,
    MSG_URL_REQUIRED,
)
from yacut.exceptions import (
    InvalidCustomIDError,
    ShortIDExistsError,
    ShortIDGenerationError,
)
from yacut.models import URLMap

bp = Blueprint('api', __name__, url_prefix='/api')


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

    try:
        url_map = URLMap.create(original, custom)
    except (
        ShortIDExistsError,
        InvalidCustomIDError,
        ShortIDGenerationError,
    ) as exc:
        return (
            jsonify({'message': str(exc)}),
            HTTPStatus.BAD_REQUEST,
        )

    return (
        jsonify(url_map.to_dict()),
        HTTPStatus.CREATED,
    )


@bp.route('/id/<string:short_id>/', methods=['GET'])
def get_original_link(short_id):
    """GET /api/id/<short_id>/ — получить оригинальную ссылку."""
    url_map = URLMap.get_by_short(short_id)
    if url_map is None:
        return (
            jsonify({'message': MSG_NOT_FOUND}),
            HTTPStatus.NOT_FOUND,
        )
    return jsonify({'url': url_map.original})
