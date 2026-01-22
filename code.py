import requests
from dotenv import load_dotenv
import os

IG_USER_ID = os.getenv("IG_USER_ID")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VIDEO_URL = os.getenv("VIDEO_URL")

# 1. Create container
resp = requests.post(
    f"https://graph.facebook.com/v24.0/{IG_USER_ID}/media",
    data={
        "media_type": "REELS",
        "video_url": VIDEO_URL,
        "caption": "Automated test video",
        "access_token": PAGE_ACCESS_TOKEN
    }
)
container_id = resp.json().get("id")
print("Container created:", container_id)

# 2. Optional: Check status
status = requests.get(
    f"https://graph.facebook.com/v24.0/{container_id}",
    params={"fields": "status_code,status", "access_token": PAGE_ACCESS_TOKEN},
)
print("Status:", status.json())

# 3. Publish
publish = requests.post(
    f"https://graph.facebook.com/v24.0/{IG_USER_ID}/media_publish",
    data={"creation_id": container_id, "access_token": PAGE_ACCESS_TOKEN},
)
print("Publish response:", publish.json())
