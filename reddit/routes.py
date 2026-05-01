from flask import Blueprint, render_template, session, jsonify, url_for, redirect, abort
from reddit.api import fetch_view, VIEW_NAMES, RedditAuthError, RedditAPIError
from cache.utils import get_cached_view, clear_user_cache
from app.extensions import limiter, session_or_ip_key
import logging

logger = logging.getLogger(__name__)

reddit_bp = Blueprint('reddit', __name__)

_VIEW_DISPLAY = {
    "saved":     ("Saved Content",   "saves"),
    "comments":  ("Comments",        "comments"),
    "submitted": ("Submitted Posts", "posts"),
    "upvoted":   ("Upvoted",         "upvotes"),
    "downvoted": ("Downvoted",       "downvotes"),
}


@reddit_bp.before_request
def require_login():
    if not session.get('access_token'):
        return redirect(url_for('authentication.index'))


@reddit_bp.route("/home")
def home():
    username = session.get('user_name', 'Redditor')
    return render_template("home.html", username=username)


@reddit_bp.route("/refresh-cache", methods=["POST"])
def refresh_cache():
    user_name = session.get('user_name')
    if user_name:
        clear_user_cache(user_name)
    return redirect(url_for('reddit.home'))


@reddit_bp.route("/<view_name>")
def view(view_name):
    if view_name not in _VIEW_DISPLAY:
        abort(404)

    view_title, item_label = _VIEW_DISPLAY[view_name]
    cached_data = get_cached_view(view_name)

    if cached_data:
        total_count = sum(len(v) for v in cached_data.values())
        return render_template("reddit.html", saved_posts=cached_data, total_count=total_count,
                               active_view=view_name, view_title=view_title,
                               item_label=item_label, loading=False)

    return render_template("reddit.html", saved_posts={}, total_count=0,
                           active_view=view_name, view_title=view_title,
                           item_label=item_label, loading=True,
                           api_url=url_for('reddit.api_view', view_name=view_name))


@reddit_bp.route("/api/<view_name>")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_view(view_name):
    if view_name not in VIEW_NAMES:
        abort(404)

    try:
        data = fetch_view(view_name)
    except RedditAuthError:
        session.clear()
        return jsonify({"error": "auth_required", "redirect": url_for('authentication.index')}), 401
    except RedditAPIError as e:
        logger.warning("Reddit API error fetching %s: %s", view_name, e)
        return jsonify({"error": "reddit_api_error", "message": str(e)}), 502

    serialized = {
        subreddit: [content.to_dict() for content in contents]
        for subreddit, contents in data.items()
    }
    total_count = sum(len(v) for v in data.values())
    return jsonify({"posts": serialized, "total_count": total_count})
