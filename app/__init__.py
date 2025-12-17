# app/__init__.py

from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'change_this_secret_key'  # change to something random

    from .routes import main
    app.register_blueprint(main)

    return app
