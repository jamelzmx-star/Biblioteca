# ============================================================
#  app/web/app_flask.py
#  Flask application factory
# ============================================================

from flask import Flask
from app.config import SECRET_KEY
import os


def crear_app() -> Flask:
    # Busca los templates en app/web/templates/
    template_dir = os.path.join(os.path.dirname(__file__), "templates")
    app = Flask(__name__, template_folder=template_dir)
    app.secret_key = SECRET_KEY

    from app.web.routes import bp
    app.register_blueprint(bp)

    return app
