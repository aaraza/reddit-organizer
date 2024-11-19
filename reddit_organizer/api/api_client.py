import json
import os
import requests

from dotenv import load_dotenv

def load_secrets():
    load_dotenv("secrets.env")

def call_saved_endpoint():
    saved = []
    headers = {
        "User-Agent": "User-Agent: MyRedditApp/0.1 by LordFlackoThePretty",
        "Authorization" : "Bearer " + os.getenv("REDDIT_BEARER_TOKEN")
    }
    request_params = {
        "limit" : "100",
    }

    url = f"https://oauth.reddit.com/user/{os.getenv("REDDIT_USERNAME")}/saved"
    
    while True:
        response = requests.get(url, headers=headers, params=request_params)
        parsed_response  = json.loads(response.content.decode())
        saved += parsed_response["data"]["children"]
        after = parsed_response["data"]["after"]
        if after is not None: request_params["after"] = after
        else: break
    
    return saved

load_secrets()
