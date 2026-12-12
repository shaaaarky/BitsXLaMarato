import os

from flask import Flask

from .db import init_db
from .demo_data import demo_data_command
from .routes import bp


def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")
    init_db()
    app.register_blueprint(bp)
    app.cli.add_command(demo_data_command)  # flask --app app demo-data <email>
    return app
