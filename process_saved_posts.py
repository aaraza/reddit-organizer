import csv

from dataclasses import asdict
from reddit_organizer.models import SavedContent
from reddit_organizer.api.response_processor import process_response
from reddit_organizer.api.api_client import call_saved_endpoint

def process():
    data = call_saved_endpoint()
    processed_data = process_response(data)
    write_output(processed_data)

def write_output(processed_data: list[SavedContent]):
    file_path = "saved.csv"
    with open(file_path, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["contentType", "title", "url", "subreddit"])
        writer.writeheader()
        for data in processed_data:
            writer.writerow(asdict(data))