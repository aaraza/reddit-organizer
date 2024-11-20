"""
Module for interacting with reddit API
"""

import json
import os
import requests

from .response_processor import process_response
from ..cache import cache_saved_content, get_saved_content
from flask import session

import logging

logger = logging.getLogger(__name__)

CLIENT_ID = "CLIENT_ID"
USER_AGENT = "User-Agent: RedditOrganizer/0.1 by aaraza"

def get_authorize_url(web_server_url: str):
    authorize_url = "https://www.reddit.com/api/v1/authorize"
    callback_endpoint = "authorize_callback"
    redirect_uri = f"{web_server_url}{callback_endpoint}"
    session["redirect_uri"] = redirect_uri
    return (
        f"{authorize_url}?client_id={os.getenv(CLIENT_ID)}&response_type=code&state=your_state"
        f"&redirect_uri={redirect_uri}&duration=temporary&scope=identity history"
    )

def handle_authorization(authoriziation_code: str):
    access_token_url = "https://www.reddit.com/api/v1/access_token"
    access_token_response = requests.post(
        access_token_url,
        auth=(os.getenv(CLIENT_ID), os.getenv("CLIENT_SECRET")),
        data={
            "grant_type": "authorization_code",
            "code": authoriziation_code,
            "redirect_uri": session["redirect_uri"]
        },
        headers={"User-Agent": USER_AGENT}        
    )
    access_token = access_token_response.json()["access_token"]
    session['access_token'] = access_token
    logger.debug(f"Access Token retrieved: {access_token}")
    return get_usename() 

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