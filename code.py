import requests
from dotenv import load_dotenv
import os
import json
import time

load_dotenv()

IG_USER_ID = os.getenv("IG_USER_ID")
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")
VIDEO_URL = os.getenv("VIDEO_URL")

# 1. Create container
print("[Step 1] Creating Media Container...")
url = f"https://graph.facebook.com/v24.0/{IG_USER_ID}/media"
payload = {
    "media_type": "REELS",
    "video_url": VIDEO_URL,
    "caption": "Automated test video",
    "access_token": PAGE_ACCESS_TOKEN
}

resp = requests.post(url, data=payload)
container_id = resp.json().get("id")

if not container_id:
    print("❌ Failed to create container:", resp.json())
    exit()

print(f"✅ Container created: {container_id}")

# 2. Wait for processing (The "Wait & Retry" Loop)
print("[Step 2] Waiting for media to process...")
status = "IN_PROGRESS"
max_attempts = 15  # 15 attempts * 10 seconds = 150 seconds max
attempts = 0

while status != "FINISHED" and attempts < max_attempts:
    attempts += 1
    time.sleep(10) # Wait 10 seconds before checking again
    
    status_url = f"https://graph.facebook.com/v24.0/{container_id}"
    params = {"fields": "status_code", "access_token": PAGE_ACCESS_TOKEN}
    
    res = requests.get(status_url, params=params).json()
    status = res.get("status_code")
    print(f"   - Attempt {attempts}: Status is {status}")

    if status == "ERROR":
        print("❌ Media processing failed:", res)
        exit()

if status != "FINISHED":
    print("❌ Timeout: Media took too long to process.")
    exit()

# 3. Publish
print("[Step 3] Publishing...")
publish_url = f"https://graph.facebook.com/v24.0/{IG_USER_ID}/media_publish"
publish_payload = {
    "creation_id": container_id, 
    "access_token": PAGE_ACCESS_TOKEN
}

publish_resp = requests.post(publish_url, data=publish_payload)
print("🚀 Final Response:", publish_resp.json())