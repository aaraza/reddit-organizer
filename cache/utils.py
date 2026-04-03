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
        redis_password = AppConfig.REDIS_PASSWORD
        cls._client = redis.Redis(host=redis_host, port=redis_port, password=redis_password, db=0)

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

def cache_submitted_posts(response: defaultdict[str, list[SavedContent]]):
    session["SUBMITTED_POSTS"] = json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )

def get_submitted_posts_cache():
    data = session.get("SUBMITTED_POSTS", None)
    if data is None:
        return None
    data = json.loads(data)
    logger.info("Returning submitted posts from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }

def cache_upvoted_posts(response: defaultdict[str, list[SavedContent]]):
    session["UPVOTED_POSTS"] = json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )

def get_upvoted_posts_cache():
    data = session.get("UPVOTED_POSTS", None)
    if data is None:
        return None
    data = json.loads(data)
    logger.info("Returning upvoted posts from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }

def cache_downvoted_posts(response: defaultdict[str, list[SavedContent]]):
    session["DOWNVOTED_POSTS"] = json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )

def get_downvoted_posts_cache():
    data = session.get("DOWNVOTED_POSTS", None)
    if data is None:
        return None
    data = json.loads(data)
    logger.info("Returning downvoted posts from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }