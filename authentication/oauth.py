from flask import session
import requests
import logging
import secrets
from reddit.api import get_usename
from config import AppConfig

logger = logging.getLogger(__name__)

CLIENT_ID = "CLIENT_ID"
USER_AGENT = "User-Agent: RedditOrganizer/0.1 by aaraza"
CALLBACK_ENDPOINT = "authorize_callback"
REDIRECT_URL = f"{AppConfig.WEB_SERVER_URL}/{CALLBACK_ENDPOINT}"


def build_auth_url(web_server_url: str):
    authorize_url = "https://www.reddit.com/api/v1/authorize"
    state = secrets.token_urlsafe(32)
    session['oauth_state'] = state
    return (
        f"{authorize_url}?client_id={AppConfig.CLIENT_ID}&response_type=code&state={state}"
        f"&redirect_uri={REDIRECT_URL}&duration=temporary&scope=identity history"
    )

def get_access_token(authoriziation_code: str):
    access_token_url = "https://www.reddit.com/api/v1/access_token"
    access_token_response = requests.post(
        access_token_url,
        auth=(AppConfig.CLIENT_ID, AppConfig.CLIENT_SECRET),
        data={
            "grant_type": "authorization_code",
            "code": authoriziation_code,
            "redirect_uri": REDIRECT_URL
        },
        headers={"User-Agent": USER_AGENT},
        timeout=60
    )
    access_token = access_token_response.json()["access_token"]
    session['access_token'] = access_token
    logger.debug(f"Access Token retrieved: {access_token}")
    return get_usename()