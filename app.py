from flask import Flask, redirect, render_template, session, url_for
from reddit.api import get_saved_posts
from cache.utils import clear_session_cache, SESSION_ID
from dotenv import load_dotenv
from authentication.routes import authentication_bp
from reddit.routes import reddit_bp
import os 
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(name)s] [%(levelname)s] %(message)s",
    datefmt="[%Y-%m-%d %H:%M:%S %z]",
)
logger = logging.getLogger(__name__)

env_file_loaded=load_dotenv(os.environ.get("ENV_FILE"))
logger.debug(f"Environment variables loaded: {env_file_loaded}")

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")
app.config["SESSION_COOKIE_SECURE"] = True
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.register_blueprint(authentication_bp)
app.register_blueprint(reddit_bp)

@app.route("/")
def index():
    return render_template("signin.html")

if __name__ == "__main__":
    app.run(
        ssl_context=(os.getenv("SSL_CERT_PATH"),  os.getenv("SSL_KEY_PATH")), 
        debug=True
    )