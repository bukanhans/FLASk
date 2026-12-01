import os
from flask import Flask
from flask_migrate import Migrate
from app.extensions import db
from flask_wtf.csrf import CSRFProtect



migrate = Migrate()
csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-ganti-di-produksi")
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL", "sqlite:///simpus.db")
    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)
    from app import models  # noqa: F401 — agar terdeteksi migrasi
    from .buku.routes import buku_bp
    from .buku.routes import anggota_bp 
    app.register_blueprint(buku_bp)
    app.register_blueprint(anggota_bp)
    return app