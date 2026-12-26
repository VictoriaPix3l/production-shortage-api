import os
from dotenv import load_dotenv
from flask import Flask
from app.extensions import db, migrate

load_dotenv()

from app.config import config


def create_app(config_name=None):
    app = Flask(__name__)

    config_name = config_name or os.getenv("APP_ENV", "development")
    config_class = config.get(config_name, config["development"])
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from app.main import main_bp
    app.register_blueprint(main_bp)

    return app