from flask import Flask, render_template
from collections import defaultdict

from reddit_organizer.api.response_processor import process_response
from reddit_organizer.api.api_client import call_saved_endpoint

app = Flask(__name__)

def group_by_subreddit(saved_contents):
    grouped = defaultdict(list)
    for content in saved_contents:
        grouped[content.subreddit].append(content)
    return grouped

def process():
    data = call_saved_endpoint()
    processed_data = process_response(data)
    return group_by_subreddit(processed_data)

@app.route("/")
def home():
    grouped_contents = process()
    return render_template("index.html", grouped_contents=grouped_contents)

if __name__ == "__main__":
    app.run(debug=True)