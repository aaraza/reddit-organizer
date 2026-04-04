from flask import Blueprint, render_template, session
from reddit.api import get_saved_posts, get_user_comments, get_submitted_posts, get_upvoted_posts, get_downvoted_posts
import logging

logger = logging.getLogger(__name__)

# Create a blueprint
reddit_bp = Blueprint('reddit', __name__)

@reddit_bp.route("/home")
def home():
    username = session.get('user_name', 'Redditor')
    return render_template("home.html", username=username)

@reddit_bp.route("/saved")
def saved():
    saved_posts = get_saved_posts()
    total_count = sum(len(v) for v in saved_posts.values())
    return render_template("reddit.html", saved_posts=saved_posts, total_count=total_count,
                           active_view="saved", view_title="Saved Content", item_label="saves")

@reddit_bp.route("/comments")
def comments():
    user_comments = get_user_comments()
    total_count = sum(len(v) for v in user_comments.values())
    return render_template("reddit.html", saved_posts=user_comments, total_count=total_count,
                           active_view="comments", view_title="Comments", item_label="comments")

@reddit_bp.route("/submitted")
def submitted():
    submitted_posts = get_submitted_posts()
    total_count = sum(len(v) for v in submitted_posts.values())
    return render_template("reddit.html", saved_posts=submitted_posts, total_count=total_count,
                           active_view="submitted", view_title="Submitted Posts", item_label="posts")

@reddit_bp.route("/upvoted")
def upvoted():
    upvoted_posts = get_upvoted_posts()
    total_count = sum(len(v) for v in upvoted_posts.values())
    return render_template("reddit.html", saved_posts=upvoted_posts, total_count=total_count,
                           active_view="upvoted", view_title="Upvoted", item_label="upvotes")

@reddit_bp.route("/downvoted")
def downvoted():
    downvoted_posts = get_downvoted_posts()
    total_count = sum(len(v) for v in downvoted_posts.values())
    return render_template("reddit.html", saved_posts=downvoted_posts, total_count=total_count,
                           active_view="downvoted", view_title="Downvoted", item_label="downvotes")