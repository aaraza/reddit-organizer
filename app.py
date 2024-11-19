from flask import Flask, render_template
from collections import defaultdict, OrderedDict

from reddit_organizer.api.api_client import get_saved_posts 

app = Flask(__name__)

@app.route("/")
def home():
    saved_posts = get_saved_posts()
    total_saved_count = sum(len(v) for v in saved_posts.values())
    return render_template("index.html", saved_posts=saved_posts, total_saved_count=total_saved_count)

if __name__ == "__main__":
    app.run(debug=True)