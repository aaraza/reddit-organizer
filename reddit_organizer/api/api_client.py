import json
import os
import requests

from dotenv import load_dotenv

def load_secrets():
    load_dotenv("secrets.env")

def call_saved_endpoint():
    headers = {
        "User-Agent": "User-Agent: MyRedditApp/0.1 by LordFlackoThePretty",
        "Authorization" : "Bearer " + os.getenv("REDDIT_BEARER_TOKEN")
    }
    url = f"https://oauth.reddit.com/user/{os.getenv("REDDIT_USERNAME")}/saved"
    request_params = {
        "limit" : "100"
    }
    response = requests.get(url, headers=headers, params=request_params)
    return json.loads(response.content.decode())

load_secrets()
