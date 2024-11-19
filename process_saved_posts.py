import csv
import json

from dataclasses import asdict
from reddit_organizer.models import ContentType, SavedContent

def process():
    data = load_data()
    processed_data = process_response(data)
    write_output(processed_data)

def process_response(response: dict) -> list[SavedContent]:
    comments = [SavedContent.from_comment(comment["data"]) for comment in filter_response(response, ContentType.Comment)]
    posts = [SavedContent.from_post(post["data"]) for post in filter_response(response, ContentType.Post)]
    return comments + posts

def filter_response(response: dict, contentType: ContentType):
    return [content for content in response["data"]["children"] if content["kind"] == contentType.value]

def load_data():
    file_path = 'samples/saved.json'
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data

def write_output(processed_data: list[SavedContent]):
    file_path = "saved.csv"
    # Open the file and write the data
    with open(file_path, mode="w", newline="") as file:
        # Create a CSV writer
        writer = csv.DictWriter(file, fieldnames=["contentType", "title", "url", "subreddit"])
        
        # Write the header row
        writer.writeheader()
        
        # Write each dataclass object as a row
        for data in processed_data:
            writer.writerow(asdict(data))