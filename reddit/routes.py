from flask import Blueprint, render_template
from reddit.api import get_saved_posts
import logging

logger = logging.getLogger(__name__)

# Create a blueprint
reddit_bp = Blueprint('reddit', __name__)

@reddit_bp.route("/saved")
def saved():
    saved_posts = get_saved_posts()
    total_saved_count = sum(len(v) for v in saved_posts.values())
    return render_template("saved.html", saved_posts=saved_posts, total_saved_count=total_saved_count)