"""
Module for interacting with reddit API
"""

import json
import os
import requests

from dotenv import load_dotenv
from .response_processor import process_response 

def get_saved_posts():
    response = _call_saved_endpoint()
    return process_response(response)

def _call_saved_endpoint():
    saved = []
    headers = _get_request_headers()
    request_params = {"limit" : "100",}

    url = f"https://oauth.reddit.com/user/{os.getenv("REDDIT_USERNAME")}/saved"
    while True:
        response = requests.get(url, headers=headers, params=request_params)
        parsed_response  = json.loads(response.content.decode())
        saved += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None: 
            request_params["after"] = after
        else: 
            break
    return saved

def _get_request_headers():
    _load_secrets()
    return {
        "User-Agent": "User-Agent: RedditOrganizer/0.1 by aaraza",
        "Authorization" : "Bearer " + os.getenv("REDDIT_BEARER_TOKEN")
    }

def _load_secrets():
    load_dotenv("secrets.env")