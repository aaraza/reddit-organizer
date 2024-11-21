"""
Module for interacting with reddit API
"""

import json
import requests

from reddit.saved_processor import process_response
from cache.utils import cache_saved_content, get_saved_content
from flask import session

import logging

logger = logging.getLogger(__name__)

USER_AGENT = "User-Agent: RedditOrganizer/0.1 by aaraza"

def get_usename():
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT
    }
    user_info = requests.get("https://oauth.reddit.com/api/v1/me", headers=headers).json()
    session['user_name'] = user_info['name']
    return user_info['name']
    
def get_saved_posts():
    cached_data = get_saved_content()
    if cached_data:
        return cached_data

    response = _call_saved_endpoint()
    response = process_response(response)
    cache_saved_content(response)
    return response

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
            params=request_params
        )
        parsed_response  = json.loads(response.content.decode())
        saved += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None: 
            request_params["after"] = after
        else: 
            break
    return saved