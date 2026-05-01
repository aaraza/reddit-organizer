"""
Module for interacting with reddit API
"""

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


class RedditAuthError(Exception):
    """Reddit rejected the access token (401)."""


class RedditAPIError(Exception):
    """Reddit API call failed for a non-auth reason."""

    def __init__(self, message, status_code=None):
        super().__init__(message)
        self.status_code = status_code


def _authed_get(url, params=None):
    headers = {
        "Authorization": f"bearer {session['access_token']}",
        "User-Agent": USER_AGENT,
    }
    try:
        response = requests.get(url, headers=headers, params=params, timeout=REQUEST_TIMEOUT)
    except requests.RequestException as e:
        logger.exception("Reddit API request failed: %s", url)
        raise RedditAPIError(f"Network error contacting Reddit: {e}") from e

    if response.status_code == 401:
        raise RedditAuthError()
    if not response.ok:
        logger.warning("Reddit API %s returned %s", url, response.status_code)
        raise RedditAPIError(
            f"Reddit returned HTTP {response.status_code}",
            status_code=response.status_code,
        )
    try:
        return response.json()
    except ValueError as e:
        raise RedditAPIError(f"Malformed JSON from Reddit: {e}") from e


def _paginate(url):
    items = []
    request_params = {"limit": "100"}
    while True:
        parsed_response = _authed_get(url, params=request_params)
        items += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is None:
            return items
        request_params["after"] = after


def get_usename():
    user_info = _authed_get("https://oauth.reddit.com/api/v1/me")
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
    return _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/comments")

def _call_saved_endpoint():
    return _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/saved")

def _call_submitted_endpoint():
    return _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/submitted")

def _call_upvoted_endpoint():
    return _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/upvoted")

def _call_downvoted_endpoint():
    return _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/downvoted")