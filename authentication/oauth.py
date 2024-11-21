from flask import session
import requests
import os
import logging
from reddit.api import get_usename

logger = logging.getLogger(__name__)

CLIENT_ID = "CLIENT_ID"
USER_AGENT = "User-Agent: RedditOrganizer/0.1 by aaraza"

def build_auth_url(web_server_url: str):
    authorize_url = "https://www.reddit.com/api/v1/authorize"
    callback_endpoint = "authorize_callback"
    redirect_uri = f"{web_server_url}{callback_endpoint}"
    session["redirect_uri"] = redirect_uri
    return (
        f"{authorize_url}?client_id={os.getenv(CLIENT_ID)}&response_type=code&state=your_state"
        f"&redirect_uri={redirect_uri}&duration=temporary&scope=identity history"
    )

def get_access_token(authoriziation_code: str):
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