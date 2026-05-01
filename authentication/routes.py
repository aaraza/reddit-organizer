from flask import Blueprint, session, redirect, url_for, request, render_template, abort
import logging
import secrets
from authentication.oauth import build_auth_url, get_access_token
from app.extensions import limiter

logger = logging.getLogger(__name__)

# Create a blueprint
authentication_bp = Blueprint('authentication', __name__)

@authentication_bp.route("/")
def index():
    return render_template("signin.html")

@authentication_bp.route("/authorize")
@limiter.limit("5/minute")
def authorize():
    return redirect(build_auth_url(request.host_url))

@authentication_bp.route("/authorize_callback")
@limiter.limit("5/minute")
def authorize_callback():
    # Get the authorization code from Reddit
    code = request.args.get("code")
    if code is None:
        abort(403)
    expected_state = session.pop('oauth_state', None)
    received_state = request.args.get("state")
    if not expected_state or not received_state or not secrets.compare_digest(expected_state, received_state):
        abort(403)
    get_access_token(code)
    return redirect(url_for('reddit.home'))

@authentication_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('authentication.index'))