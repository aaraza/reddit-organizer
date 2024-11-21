from collections import defaultdict
from reddit.models import SavedContent
import redis
import logging
import os
from flask import session
import json

logger = logging.getLogger(__name__)

redis_host = os.getenv("REDIS_HOST")
redis_port = os.getenv("REDIS_PORT")
logger.info(f"Connecting to redis: host={redis_host}; port={redis_port}")
redis_client = redis.Redis(host='localhost', port=6379, db=0) 
SESSION_ID="SESSION_ID"

def cache_saved_content(response: defaultdict[str, list[SavedContent]]):
    logger.info(f"Inserting into cache for session {session[SESSION_ID]}")
    redis_client.set(
        _saved_content_key(),
        json.dumps(
            {
                key: [content.to_dict() for content in value]
                for key, value in response.items()
            }
        )
    )

def get_saved_content():
    data = redis_client.get(_saved_content_key())
    if data == None: # cache miss
        logger.info("No data in cache")
        return False
    json_string = data.decode("utf-8")
    data = json.loads(json_string)
    logger.info("Returning data from cache")
    return {
        key: [SavedContent.from_dict(content) for content in value]
        for key, value in data.items()
    }

def _saved_content_key():
    return f"{session[SESSION_ID]}:SAVED_CONTENT"

def clear_session_cache():
    logger.info(f"Clearing redis cache for session {session[SESSION_ID]}")
    keys_to_delete = redis_client.scan_iter(session[SESSION_ID] + "*")
    for key in keys_to_delete:
        redis_client.delete(key)