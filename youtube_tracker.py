# youtube_tracker.py
import requests
import json
from config import YOUTUBE_API_KEY, MRBEAST_CHANNEL_ID

STORAGE_FILE = "storage.json"

def load_storage():
    try:
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"youtube_last_video_id": None}

def save_storage(data):
    with open(STORAGE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def check_youtube():
    storage = load_storage()

    url = (
        "https://www.googleapis.com/youtube/v3/search"
        f"?key={YOUTUBE_API_KEY}"
        f"&channelId={MRBEAST_CHANNEL_ID}"
        "&part=snippet"
        "&order=date"
        "&maxResults=1"
    )

    response = requests.get(url).json()
    item = response["items"][0]

    video_id = item["id"].get("videoId")
    title = item["snippet"]["title"]

    if not video_id:
        return None

    if video_id != storage.get("youtube_last_video_id"):
        storage["youtube_last_video_id"] = video_id
        save_storage(storage)

        return {
            "platform": "YouTube",
            "title": title,
            "url": f"https://www.youtube.com/watch?v={video_id}"
        }

    return None
