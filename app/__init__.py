import logging
from flask import Flask
from flask_session import Session
from werkzeug.middleware.proxy_fix import ProxyFix

from config import AppConfig
from authentication.routes import authentication_bp
from reddit.routes import reddit_bp
from app.errors import error_bp
from app.extensions import limiter
from cache.utils import RedisCache


def create_app():
    app = Flask(__name__)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)
    app.config["DEBUG"] = AppConfig.DEBUG
    app.config["SECRET_KEY"] = AppConfig.FLASK_SECRET_KEY
    app.config["SESSION_COOKIE_SECURE"] = True
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    RedisCache.initialize()
    app.config['SESSION_TYPE'] = 'redis'
    app.config['SESSION_REDIS'] = RedisCache.get_client()
    app.config['SESSION_USE_SIGNER'] = True  # Sign session cookies
    app.config['SESSION_KEY_PREFIX'] = 'flask-session:'  # Prefix for session keys in Redis
    app.config['SESSION_PERMANENT'] = False  # Sessions are not permanent by default
    Session(app)

    app.config['RATELIMIT_STORAGE_URI'] = (
        f"redis://:{AppConfig.REDIS_PASSWORD}@{AppConfig.REDIS_HOST}:{AppConfig.REDIS_PORT}/1"
    )
    limiter.init_app(app)

    app.register_blueprint(error_bp)
    app.register_blueprint(authentication_bp)
    app.register_blueprint(reddit_bp)

    logging.basicConfig(
        level=AppConfig.LOGGING_LEVEL,
        format="%(asctime)s [%(name)s] [%(levelname)s] %(message)s",
        datefmt="[%Y-%m-%d %H:%M:%S %z]",
    )

    return app