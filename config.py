import os
import logging
from dotenv import load_dotenv

class AppConfig:
    logger = logging.getLogger(__name__)
    
    env_file_loaded=load_dotenv(os.getenv("ENV_FILE"))
    logger.debug(f"Environment variables loaded: {env_file_loaded}")
    
    REDDIT_API_CLIENT_ID = os.getenv("REDDIT_API_CLIENT_ID")
    REDDIT_API_CLIENT_SECRET = os.getenv("REDDIT_API_CLIENT_SECRET")
    DEBUG = os.getenv("DEBUG", False) in ["true", "TRUE", "True"]
    LOGGING_LEVEL = logging.DEBUG if os.getenv("LOGGING_LEVEL") == "DEBUG" else logging.INFO
    FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY")
    REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
    REDIS_PASSWORD = os.getenv("REDIS_PASSWORD")
    WEB_SERVER_URL = os.getenv("WEB_SERVER_URL", "https://127.0.0.1")