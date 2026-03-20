from flasgger import Swagger
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app(config_object="config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)

    db.init_app(app)

    Swagger(
        app,
        template={
            "info": {"title": "Project Portfolio API", "version": "1.0"},
            "basePath": "/",
        },
        config={
            "headers": [],
            "specs": [{"endpoint": "apispec", "route": "/apispec.json"}],
            "static_url_path": "/flasgger_static",
            "swagger_ui": True,
            "specs_route": "/docs",
        },
    )

    from app.views.projects import bp

    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()

    return app
