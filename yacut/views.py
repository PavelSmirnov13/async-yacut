"""View-функции пользовательского интерфейса YaCut."""
from flask import Blueprint, flash, redirect, render_template

from yacut.constants import (
    MSG_GENERATION_FAILED,
    MSG_SHORT_ID_EXISTS,
)
from yacut.exceptions import (
    InvalidCustomIDError,
    ShortIDExistsError,
    ShortIDGenerationError,
)
from yacut.forms import FileUploadForm, URLForm
from yacut.models import URLMap
from yacut.yandex_disk import upload_files

bp = Blueprint('main', __name__)


@bp.route('/', methods=['GET', 'POST'])
def index():
    """Главная страница: форма укорачивания ссылки."""
    form = URLForm()
    short_url = None
    if form.validate_on_submit():
        try:
            url_map = URLMap.create(
                form.original_link.data,
                form.custom_id.data or None,
            )
        except (ShortIDExistsError, InvalidCustomIDError):
            flash(MSG_SHORT_ID_EXISTS, 'error')
            return render_template('index.html', form=form)
        except ShortIDGenerationError:
            flash(MSG_GENERATION_FAILED, 'error')
            return render_template('index.html', form=form)
        short_url = url_map.get_short_url()
    return render_template(
        'index.html', form=form, short_url=short_url
    )


@bp.route('/files', methods=['GET', 'POST'])
def files_view():
    """Страница загрузки файлов на Яндекс.Диск."""
    form = FileUploadForm()
    results = []
    if form.validate_on_submit():
        results = upload_files(form.files.data)
    return render_template(
        'files.html', form=form, results=results
    )


@bp.route('/<short>')
def redirect_view(short):
    """Редирект по короткому идентификатору на оригинальную ссылку."""
    url_map = URLMap.get_or_404(short)
    return redirect(url_map.original)
