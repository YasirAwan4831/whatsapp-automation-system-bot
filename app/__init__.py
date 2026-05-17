"""Flask application factory."""

from flask import Flask

from utils.config import Config
from app.logger_system import setup_logging


def create_app() -> Flask:
    """Create and configure the Flask application."""
    Config.ensure_dirs()
    setup_logging()

    app = Flask(
        __name__,
        template_folder=str(Config.BASE_DIR / "templates"),
        static_folder=str(Config.BASE_DIR / "static"),
    )
    app.config.from_object(Config)
    app.secret_key = Config.SECRET_KEY

    from app.routes import main_bp, api_bp
    from app.webhook import webhook_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(webhook_bp)

    return app
