from ..models import SavedContent
from ..models import ContentType

def process_response(response: list[dict]) -> list[SavedContent]:
    comments = [SavedContent.from_comment(comment["data"]) for comment in filter_response(response, ContentType.Comment)]
    posts = [SavedContent.from_post(post["data"]) for post in filter_response(response, ContentType.Post)]
    return comments + posts

def filter_response(response: list[dict], contentType: ContentType):
    return [content for content in response if content["kind"] == contentType.value]