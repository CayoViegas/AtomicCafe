from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.extensions import db, migrate
from app.controllers.main import main_bp

def create_app(test_config=None):
    app = Flask(__name__)

    CORS(app)

    if test_config:
        app.config.from_mapping(test_config)
    else:
        app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(main_bp)
    
    from app.models import product

    return app