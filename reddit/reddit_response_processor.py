from collections import defaultdict
from reddit.models import SavedContent, ContentType

def process_saved_response(response: list[dict]) -> dict[str, list[SavedContent]]:
    processed_response = []
    for saved in response:
        if saved["kind"] == ContentType.Comment.value:
            processed_response.append(SavedContent.from_comment(saved["data"]))
        elif saved["kind"] == ContentType.Post.value:
            processed_response.append(SavedContent.from_post(saved["data"]))
    return _group_by_subreddit(processed_response)

def process_comments_response(response: list[dict]) -> dict[str, list[SavedContent]]:
    processed_response = []
    for comment in response:
        if comment["kind"] == ContentType.Comment.value:
            processed_response.append(SavedContent.from_comment(comment["data"]))
    return _group_by_subreddit(processed_response)

def process_submitted_response(response: list[dict]) -> dict[str, list[SavedContent]]:
    processed_response = []
    for post in response:
        if post["kind"] == ContentType.Post.value:
            processed_response.append(SavedContent.from_post(post["data"]))
    return _group_by_subreddit(processed_response)

def process_voted_response(response: list[dict]) -> dict[str, list[SavedContent]]:
    processed_response = []
    for item in response:
        if item["kind"] == ContentType.Comment.value:
            processed_response.append(SavedContent.from_comment(item["data"]))
        elif item["kind"] == ContentType.Post.value:
            processed_response.append(SavedContent.from_post(item["data"]))
    return _group_by_subreddit(processed_response)

def _group_by_subreddit(saved_contents):
    grouped = defaultdict(list)
    for content in saved_contents:
        grouped[content.subreddit].append(content)
    return grouped
