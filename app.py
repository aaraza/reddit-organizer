from flask import Flask, render_template
from reddit_organizer.api.client import get_saved_posts 
from dotenv import load_dotenv
import os 

app = Flask(__name__)

@app.route("/")
def home():
    saved_posts = get_saved_posts()
    total_saved_count = sum(len(v) for v in saved_posts.values())
    return render_template("index.html", saved_posts=saved_posts, total_saved_count=total_saved_count)

def initialize_app():
    load_dotenv(os.environ.get("ENV_FILE"))

initialize_app()

if __name__ == "__main__":
    app.run(
        ssl_context=(os.getenv("SSL_CERT_PATH"),  os.getenv("SSL_KEY_PATH")), 
        debug=True
    )
