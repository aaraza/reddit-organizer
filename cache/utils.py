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
    logger.info(f"Inserting into cache for session {session[SESSION_ID]}")
    RedisCache.get_client().set(
        _saved_content_key(),
        json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )
    )

def get_saved_content():
    data = RedisCache.get_client().get(_saved_content_key())
    if data is None: # cache miss
        logger.info("No data in cache")
        return False
    json_string = data.decode("utf-8")
    data = json.loads(json_string)
    logger.info("Returning data from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }

def clear_session_cache():
    logger.info(f"Clearing redis cache for session {session[SESSION_ID]}")
    keys_to_delete = RedisCache.get_client().scan_iter(session[SESSION_ID] + "*")
    for key in keys_to_delete:
        RedisCache.get_client().delete(key)

def _saved_content_key():
    return f"{session[SESSION_ID]}:SAVED_CONTENT"