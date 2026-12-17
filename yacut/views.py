"""View-функции пользовательского интерфейса YaCut."""
from flask import Blueprint, flash, redirect, render_template, url_for

from yacut import db
from yacut.constants import MSG_SHORT_ID_EXISTS
from yacut.forms import FileUploadForm, URLForm
from yacut.models import URLMap
from yacut.utils import get_unique_short_id
from yacut.yandex_disk import upload_files

bp = Blueprint('main', __name__)


@bp.route('/', methods=['GET', 'POST'])
def index():
    """Главная страница: форма укорачивания ссылки."""
    form = URLForm()
    short_url = None
    if form.validate_on_submit():
        short = form.custom_id.data or get_unique_short_id()
        if URLMap.query.filter_by(short=short).first():
            flash(MSG_SHORT_ID_EXISTS, 'error')
            return render_template('index.html', form=form)
        url_map = URLMap(original=form.original_link.data, short=short)
        db.session.add(url_map)
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            flash(MSG_SHORT_ID_EXISTS, 'error')
            return render_template('index.html', form=form)
        short_url = url_for(
            'main.redirect_view', short=short, _external=True
        )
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
    url_map = URLMap.query.filter_by(short=short).first_or_404()
    return redirect(url_map.original)
