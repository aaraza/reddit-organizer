from flask import Blueprint, render_template, session, jsonify, url_for, redirect
from reddit.api import (get_saved_posts, get_user_comments, get_submitted_posts,
                        get_upvoted_posts, get_downvoted_posts,
                        RedditAuthError, RedditAPIError)
from cache.utils import (get_saved_content, get_user_comments_cache,
                         get_submitted_posts_cache, get_upvoted_posts_cache,
                         get_downvoted_posts_cache)
from app.extensions import limiter, session_or_ip_key
import logging

logger = logging.getLogger(__name__)

# Create a blueprint
reddit_bp = Blueprint('reddit', __name__)


@reddit_bp.before_request
def require_login():
    if not session.get('access_token'):
        return redirect(url_for('authentication.index'))

# View configuration: maps view name to its properties
_VIEW_CONFIG = {
    "saved": {
        "cache_fn": get_saved_content,
        "fetch_fn": get_saved_posts,
        "view_title": "Saved Content",
        "item_label": "saves",
    },
    "comments": {
        "cache_fn": get_user_comments_cache,
        "fetch_fn": get_user_comments,
        "view_title": "Comments",
        "item_label": "comments",
    },
    "submitted": {
        "cache_fn": get_submitted_posts_cache,
        "fetch_fn": get_submitted_posts,
        "view_title": "Submitted Posts",
        "item_label": "posts",
    },
    "upvoted": {
        "cache_fn": get_upvoted_posts_cache,
        "fetch_fn": get_upvoted_posts,
        "view_title": "Upvoted",
        "item_label": "upvotes",
    },
    "downvoted": {
        "cache_fn": get_downvoted_posts_cache,
        "fetch_fn": get_downvoted_posts,
        "view_title": "Downvoted",
        "item_label": "downvotes",
    },
}

def _render_view(view_name):
    """Render a content view. If data is cached, render with data immediately.
    Otherwise render with a loading state and let JS fetch from the API."""
    config = _VIEW_CONFIG[view_name]
    cached_data = config["cache_fn"]()

    if cached_data:
        total_count = sum(len(v) for v in cached_data.values())
        return render_template("reddit.html", saved_posts=cached_data, total_count=total_count,
                               active_view=view_name, view_title=config["view_title"],
                               item_label=config["item_label"], loading=False)

    return render_template("reddit.html", saved_posts={}, total_count=0,
                           active_view=view_name, view_title=config["view_title"],
                           item_label=config["item_label"], loading=True,
                           api_url=url_for(f'reddit.api_{view_name}'))

def _api_fetch(view_name):
    """API endpoint that fetches data from Reddit and returns JSON."""
    config = _VIEW_CONFIG[view_name]
    try:
        data = config["fetch_fn"]()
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


@reddit_bp.route("/home")
def home():
    username = session.get('user_name', 'Redditor')
    return render_template("home.html", username=username)

@reddit_bp.route("/saved")
def saved():
    return _render_view("saved")

@reddit_bp.route("/comments")
def comments():
    return _render_view("comments")

@reddit_bp.route("/submitted")
def submitted():
    return _render_view("submitted")

@reddit_bp.route("/upvoted")
def upvoted():
    return _render_view("upvoted")

@reddit_bp.route("/downvoted")
def downvoted():
    return _render_view("downvoted")

# JSON API endpoints for async loading
@reddit_bp.route("/api/saved")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_saved():
    return _api_fetch("saved")

@reddit_bp.route("/api/comments")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_comments():
    return _api_fetch("comments")

@reddit_bp.route("/api/submitted")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_submitted():
    return _api_fetch("submitted")

@reddit_bp.route("/api/upvoted")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_upvoted():
    return _api_fetch("upvoted")

@reddit_bp.route("/api/downvoted")
@limiter.limit("30/minute", key_func=session_or_ip_key)
def api_downvoted():
    return _api_fetch("downvoted")
