import os
import logging
from dotenv import load_dotenv

class AppConfig:
    logger = logging.getLogger(__name__)
    
    env_file_loaded=load_dotenv(os.getenv("ENV_FILE"))
    logger.debug(f"Environment variables loaded: {env_file_loaded}")
    
    DEBUG = os.getenv("DEBUG", False) in ["true", "TRUE", "True"]
    LOGGING_LEVEL = logging.DEBUG if os.getenv("LOGGING_LEVEL") == "DEBUG" else logging.INFO
    SSL_CERT_PATH = os.getenv("SSL_CERT_PATH")
    SSL_KEY_PATH = os.getenv("SSL_KEY_PATH")
    FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY")
    REDIS_HOST = os.getenv("REDIS_HOST")
    REDIS_PORT = os.getenv("REDIS_PORT")