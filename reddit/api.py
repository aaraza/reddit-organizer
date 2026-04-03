"""
Module for interacting with reddit API
"""

import json
import requests

from reddit.reddit_response_processor import process_saved_response, process_comments_response, process_submitted_response, process_voted_response
from cache.utils import (cache_saved_content, get_saved_content,
                         cache_user_comments, get_user_comments_cache,
                         cache_submitted_posts, get_submitted_posts_cache,
                         cache_upvoted_posts, get_upvoted_posts_cache,
                         cache_downvoted_posts, get_downvoted_posts_cache)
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

def get_submitted_posts():
    cached_data = get_submitted_posts_cache()
    if cached_data:
        return cached_data

    response = _call_submitted_endpoint()
    response = process_submitted_response(response)
    cache_submitted_posts(response)
    return response

def get_upvoted_posts():
    cached_data = get_upvoted_posts_cache()
    if cached_data:
        return cached_data

    response = _call_upvoted_endpoint()
    response = process_voted_response(response)
    cache_upvoted_posts(response)
    return response

def get_downvoted_posts():
    cached_data = get_downvoted_posts_cache()
    if cached_data:
        return cached_data

    response = _call_downvoted_endpoint()
    response = process_voted_response(response)
    cache_downvoted_posts(response)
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

def _call_submitted_endpoint():
    submitted = []
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    request_params = {"limit": "100"}
    while True:
        response = requests.get(
            f"https://oauth.reddit.com/user/{session['user_name']}/submitted",
            headers=headers,
            params=request_params,
            timeout=REQUEST_TIMEOUT
        )
        parsed_response = json.loads(response.content.decode())
        submitted += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None:
            request_params["after"] = after
        else:
            break
    return submitted

def _call_upvoted_endpoint():
    upvoted = []
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    request_params = {"limit": "100"}
    while True:
        response = requests.get(
            f"https://oauth.reddit.com/user/{session['user_name']}/upvoted",
            headers=headers,
            params=request_params,
            timeout=REQUEST_TIMEOUT
        )
        parsed_response = json.loads(response.content.decode())
        upvoted += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None:
            request_params["after"] = after
        else:
            break
    return upvoted

def _call_downvoted_endpoint():
    downvoted = []
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    request_params = {"limit": "100"}
    while True:
        response = requests.get(
            f"https://oauth.reddit.com/user/{session['user_name']}/downvoted",
            headers=headers,
            params=request_params,
            timeout=REQUEST_TIMEOUT
        )
        parsed_response = json.loads(response.content.decode())
        downvoted += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None:
            request_params["after"] = after
        else:
            break
    return downvoted