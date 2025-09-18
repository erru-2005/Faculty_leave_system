import os
from flask import Flask
from .config import get_config
from .extensions import mongo, login_manager

def create_app():
    app = Flask(__name__, instance_relative_config=False)

    # Load config
    config_class = get_config(os.getenv("FLASK_ENV", "development"))
    app.config.from_object(config_class)

    # Initialize extensions
    mongo.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "admin.login"  # admin login view

    # Register blueprints
    from .blueprints.admin import admin_bp
    from .blueprints.faculty import faculty_bp

    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(faculty_bp)

    # Basic health check route
    @app.get("/health")
    def health_check():
        return {"status": "ok"}, 200

    return app
