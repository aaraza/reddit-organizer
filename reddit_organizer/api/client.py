"""
Module for interacting with reddit API
"""

import json
import os
import requests

from .response_processor import process_response

CLIENT_ID = "CLIENT_ID"

def get_authorize_url(web_server_url: str):
    auth_url = "https://www.reddit.com/api/v1/authorize"
    callback_endpoint = "authorize_callback"
    redirect_uri = f"{web_server_url}{callback_endpoint}"
    return (
        f"{auth_url}?client_id={os.getenv(CLIENT_ID)}&response_type=code&state=your_state"
        f"&redirect_uri={redirect_uri}&duration=temporary&scope=identity"
    )
    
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
    return {
        "User-Agent": "User-Agent: RedditOrganizer/0.1 by aaraza",
        "Authorization" : "Bearer " + os.getenv("REDDIT_BEARER_TOKEN")
    }