"""Обработчики ошибок для UI и API."""
from http import HTTPStatus

from flask import Blueprint, jsonify, render_template, request

from yacut.constants import MSG_NOT_FOUND

bp = Blueprint('errors', __name__)


def _is_api_request() -> bool:
    """Вернуть True, если запрос адресован API-эндпоинту."""
    return request.path.startswith('/api/')


@bp.app_errorhandler(HTTPStatus.NOT_FOUND)
def not_found(error):
    """404: JSON для API, HTML-страница для UI."""
    if _is_api_request():
        return (
            jsonify({'message': MSG_NOT_FOUND}),
            HTTPStatus.NOT_FOUND,
        )
    return (
        render_template('errors/404.html'),
        HTTPStatus.NOT_FOUND,
    )


@bp.app_errorhandler(HTTPStatus.INTERNAL_SERVER_ERROR)
def internal_error(error):
    """500: JSON для API, HTML-страница для UI."""
    if _is_api_request():
        return (
            jsonify({'message': 'Внутренняя ошибка сервера'}),
            HTTPStatus.INTERNAL_SERVER_ERROR,
        )
    return (
        render_template('errors/500.html'),
        HTTPStatus.INTERNAL_SERVER_ERROR,
    )
