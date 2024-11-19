from collections import defaultdict 
from ..models import SavedContent
from ..models import ContentType

def process_response(response: list[dict]) -> list[SavedContent]:
    processed_response = []
    for saved in response:
        if saved["kind"] == ContentType.Comment.value:
            processed_response.append(SavedContent.from_comment(saved["data"]))
        elif saved["kind"] == ContentType.Post.value:
            processed_response.append(SavedContent.from_post(saved["data"]))
    return _group_by_subreddit(processed_response)


def _group_by_subreddit(saved_contents):
    grouped = defaultdict(list)
    for content in saved_contents:
        grouped[content.subreddit].append(content)
    return grouped