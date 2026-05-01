"""
Module for interacting with reddit API
"""

import requests

from reddit.reddit_response_processor import (
    process_saved_response, process_comments_response,
    process_submitted_response, process_voted_response,
)
from cache.utils import cache_view, get_cached_view
from flask import session

import logging

logger = logging.getLogger(__name__)

USER_AGENT = "RedditOrganizer/1.0 by aaraza"
REQUEST_TIMEOUT = 60

_VIEW_ENDPOINTS = {
    "saved": ("saved", process_saved_response),
    "comments": ("comments", process_comments_response),
    "submitted": ("submitted", process_submitted_response),
    "upvoted": ("upvoted", process_voted_response),
    "downvoted": ("downvoted", process_voted_response),
}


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


def get_username():
    user_info = _authed_get("https://oauth.reddit.com/api/v1/me")
    session['user_name'] = user_info['name']
    return user_info['name']


def fetch_view(view_name: str):
    cached = get_cached_view(view_name)
    if cached:
        return cached

    path, processor = _VIEW_ENDPOINTS[view_name]
    raw = _paginate(f"https://oauth.reddit.com/user/{session['user_name']}/{path}")
    processed = processor(raw)
    cache_view(view_name, processed)
    return processed


VIEW_NAMES = frozenset(_VIEW_ENDPOINTS.keys())
