"""Пакет приложения YaCut."""
import os

from dotenv import load_dotenv
from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    """Собрать и настроить экземпляр Flask-приложения."""
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv(
        'DATABASE_URI', 'sqlite:///db.sqlite3'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['DISK_TOKEN'] = os.getenv('DISK_TOKEN', '')

    db.init_app(app)
    migrate.init_app(app, db)

    from yacut import models

    from yacut.views import bp as main_bp
    from yacut.api_views import bp as api_bp
    from yacut.error_handlers import bp as errors_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(errors_bp)

    return app


app = create_app()
