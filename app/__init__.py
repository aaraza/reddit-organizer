import logging
from flask import Flask

from config import AppConfig
from authentication.routes import authentication_bp
from reddit.routes import reddit_bp
from app.errors import error_bp
from cache.utils import RedisCache

def create_app():
    app = Flask(__name__)
    app.config["DEBUG"] = AppConfig.DEBUG
    app.config["SECRET_KEY"] = AppConfig.FLASK_SECRET_KEY
    app.config["SESSION_COOKIE_SECURE"] = True
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    
    app.register_blueprint(error_bp)
    app.register_blueprint(authentication_bp)
    app.register_blueprint(reddit_bp)

    logging.basicConfig(
        level=AppConfig.LOGGING_LEVEL,
        format="%(asctime)s [%(name)s] [%(levelname)s] %(message)s",
        datefmt="[%Y-%m-%d %H:%M:%S %z]",
    )

    RedisCache.initialize()
    
    return app