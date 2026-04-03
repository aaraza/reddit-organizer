from flask import Blueprint, render_template
from reddit.api import get_saved_posts, get_user_comments
import logging

logger = logging.getLogger(__name__)

# Create a blueprint
reddit_bp = Blueprint('reddit', __name__)

@reddit_bp.route("/saved")
def saved():
    saved_posts = get_saved_posts()
    total_saved_count = sum(len(v) for v in saved_posts.values())
    return render_template("reddit.html", saved_posts=saved_posts, total_saved_count=total_saved_count, active_view="saved")

@reddit_bp.route("/comments")
def comments():
    user_comments = get_user_comments()
    total_comments_count = sum(len(v) for v in user_comments.values())
    return render_template("reddit.html", saved_posts=user_comments, total_saved_count=total_comments_count, active_view="comments")