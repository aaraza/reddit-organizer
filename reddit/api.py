"""
Module for interacting with reddit API
"""

import json
import requests

from reddit.reddit_response_processor import process_saved_response, process_comments_response
from cache.utils import cache_saved_content, get_saved_content, cache_user_comments, get_user_comments_cache
from flask import session

import logging

logger = logging.getLogger(__name__)

USER_AGENT = "User-Agent: RedditOrganizer/0.1 by aaraza"
REQUEST_TIMEOUT = 60

def get_usename():
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT
    }
    user_info = requests.get("https://oauth.reddit.com/api/v1/me", headers=headers, timeout=REQUEST_TIMEOUT).json()
    session['user_name'] = user_info['name']
    return user_info['name']
    
def get_saved_posts():
    cached_data = get_saved_content()
    if cached_data:
        return cached_data

    response = _call_saved_endpoint()
    response = process_saved_response(response)
    cache_saved_content(response)
    return response

def get_user_comments():
    cached_data = get_user_comments_cache()
    if cached_data:
        return cached_data

    response = _call_comments_endpoint()
    response = process_comments_response(response)
    cache_user_comments(response)
    return response

def _call_comments_endpoint():
    comments = []
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    request_params = {"limit": "100"}
    while True:
        response = requests.get(
            f"https://oauth.reddit.com/user/{session['user_name']}/comments",
            headers=headers,
            params=request_params,
            timeout=REQUEST_TIMEOUT
        )
        parsed_response = json.loads(response.content.decode())
        comments += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None:
            request_params["after"] = after
        else:
            break
    return comments

def _call_saved_endpoint():
    saved = []
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    request_params = {"limit" : "100",}
    while True:
        response = requests.get(
            f"https://oauth.reddit.com/user/{session['user_name']}/saved",
            headers=headers,
            params=request_params,
            timeout=REQUEST_TIMEOUT
        )
        parsed_response  = json.loads(response.content.decode())
        saved += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None: 
            request_params["after"] = after
        else: 
            break
    return saved