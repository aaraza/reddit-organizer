import os
import logging
from dotenv import load_dotenv

class AppConfig:
    logger = logging.getLogger(__name__)
    
    env_file_loaded=load_dotenv(os.getenv("ENV_FILE"))
    logger.debug(f"Environment variables loaded: {env_file_loaded}")
    
    CLIENT_ID = os.getenv("CLIENT_ID")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET")
    DEBUG = os.getenv("DEBUG", False) in ["true", "TRUE", "True"]
    LOGGING_LEVEL = logging.DEBUG if os.getenv("LOGGING_LEVEL") == "DEBUG" else logging.INFO
    FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY")
    REDIS_HOST = os.getenv("REDIS_HOST")
    REDIS_PORT = int(os.getenv("REDIS_PORT"))
    WEB_SERVER_URL = os.getenv("WEB_SERVER_URL")