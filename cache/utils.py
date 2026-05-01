from collections import defaultdict
from reddit.models import SavedContent
import redis
import logging
from flask import session
import json

from config import AppConfig

logger = logging.getLogger(__name__)

_SESSION_KEYS = {
    "saved": "SAVED_CONTENT",
    "comments": "USER_COMMENTS",
    "submitted": "SUBMITTED_POSTS",
    "upvoted": "UPVOTED_POSTS",
    "downvoted": "DOWNVOTED_POSTS",
}


class RedisCache:
    _client = None

    @classmethod
    def initialize(cls):
        redis_host = AppConfig.REDIS_HOST
        redis_port = int(AppConfig.REDIS_PORT)
        logger.info(f"Connecting to redis: host={redis_host}; port={redis_port}")
        redis_password = AppConfig.REDIS_PASSWORD
        cls._client = redis.Redis(host=redis_host, port=redis_port, password=redis_password, db=0)

    @classmethod
    def get_client(cls) -> redis.Redis:
        if cls._client is None:
            raise RuntimeError("Redis client is not initialized. Call `initialize` first.")
        return cls._client


def cache_view(view_name: str, response: defaultdict[str, list[SavedContent]]):
    session[_SESSION_KEYS[view_name]] = json.dumps({
        key: [content.to_dict() for content in value]
        for key, value in response.items()
    })


def get_cached_view(view_name: str):
    data = session.get(_SESSION_KEYS[view_name])
    if data is None:
        return None
    logger.info("Returning %s from cache", view_name)
    parsed = json.loads(data)
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in parsed.items()
    }
