import json
import logging
from collections import defaultdict

import redis
from flask import session

from config import AppConfig
from reddit.models import SavedContent

logger = logging.getLogger(__name__)

CACHE_TTL_SECONDS = 24 * 60 * 60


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


def _cache_key(view_name: str) -> str:
    return f"view-cache:{session['user_name']}:{view_name}"


def cache_view(view_name: str, response: defaultdict[str, list[SavedContent]]):
    serialized = json.dumps({
        key: [content.to_dict() for content in value]
        for key, value in response.items()
    })
    RedisCache.get_client().setex(_cache_key(view_name), CACHE_TTL_SECONDS, serialized)


def get_cached_view(view_name: str):
    raw = RedisCache.get_client().get(_cache_key(view_name))
    if raw is None:
        return None
    logger.info("Returning %s from cache", view_name)
    parsed = json.loads(raw)
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in parsed.items()
    }


def clear_user_cache(user_name: str):
    client = RedisCache.get_client()
    keys = list(client.scan_iter(match=f"view-cache:{user_name}:*"))
    if keys:
        client.delete(*keys)
