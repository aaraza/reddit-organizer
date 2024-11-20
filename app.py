from flask import Flask, redirect, render_template, request, session, url_for
from reddit_organizer.api.client import get_saved_posts, get_authorize_url, handle_authorization
from reddit_organizer.cache import redis_client, SESSION_ID
from dotenv import load_dotenv
import os 
import logging
import uuid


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

@app.before_request
def route_authenticated_requests():
    if 'access_token' in session and request.endpoint not in ['logout', 'saved', 'static']:
        return redirect(url_for('saved'))
    
@app.before_request
def route_unauthenticated_requests():
    if request.endpoint in ['authorize_callback', 'saved'] and SESSION_ID not in session:
        logger.info("Here?")
        return redirect(url_for('index'))

@app.route("/")
def index():
    return render_template("signin.html")

@app.route("/authorize")
def authorize():
    session[SESSION_ID] = uuid.uuid4()
    logger.info(f"Session ID created: {session[SESSION_ID]}")
    return redirect(get_authorize_url(request.host_url))

@app.route("/authorize_callback")
def authorize_callback():
    # Get the authorization code from Reddit
    code = request.args.get("code")
    handle_authorization(code)
    return redirect(url_for('saved'))

@app.route("/saved")
def saved():
    saved_posts = get_saved_posts()
    total_saved_count = sum(len(v) for v in saved_posts.values())
    return render_template("saved.html", saved_posts=saved_posts, total_saved_count=total_saved_count)

@app.route('/logout')
def logout():
    redis_client.delete(str(session[SESSION_ID]))
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(
        ssl_context=(os.getenv("SSL_CERT_PATH"),  os.getenv("SSL_KEY_PATH")), 
        debug=True
    )