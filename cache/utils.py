from collections import defaultdict
from reddit.models import SavedContent
import redis
import logging
from flask import session
import json

from config import AppConfig

SESSION_ID="SESSION_ID"
logger = logging.getLogger(__name__)

class RedisCache:
    _client = None

    @classmethod
    def initialize(cls):
        redis_host = AppConfig.REDIS_HOST
        redis_port = int(AppConfig.REDIS_PORT)
        logger.info(f"Connecting to redis: host={redis_host}; port={redis_port}")
        cls._client = redis.Redis(host=redis_host, port=redis_port, db=0)

    @classmethod
    def get_client(cls) -> redis.Redis:
        if cls._client is None:
            raise RuntimeError("Redis client is not initialized. Call `initialize` first.")
        return cls._client

def cache_saved_content(response: defaultdict[str, list[SavedContent]]):
    session["SAVED_CONTENT"] = json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )

def get_saved_content():
    data = session.get("SAVED_CONTENT", None)
    if data is None:
        return None
    data = json.loads(data)
    logger.info("Returning saved content from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }

def cache_user_comments(response: defaultdict[str, list[SavedContent]]):
    session["USER_COMMENTS"] = json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )

def get_user_comments_cache():
    data = session.get("USER_COMMENTS", None)
    if data is None:
        return None
    data = json.loads(data)
    logger.info("Returning user comments from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }