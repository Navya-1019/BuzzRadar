from googleapiclient.discovery import build
from pymongo import MongoClient
from datetime import datetime

# Your YouTube API Key
API_KEY = "AIzaSyBEIeId2bflzBU8hOUeuv08qk8wYeHrmKw"

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["buzzradar"]
collection = db["trending_videos"]

# Connect to YouTube
youtube = build("youtube", "v3", developerKey=API_KEY)

def fetch_trending_videos():
    print("Fetching trending videos from YouTube India...")
    
    request = youtube.videos().list(
        part="snippet,statistics",
        chart="mostPopular",
        regionCode="IN",
        maxResults=50
    )
    response = request.execute()

    videos = []
    for item in response["items"]:
        video = {
            "video_id": item["id"],
            "title": item["snippet"]["title"],
            "channel": item["snippet"]["channelTitle"],
            "category_id": item["snippet"]["categoryId"],
            "published_at": item["snippet"]["publishedAt"],
            "views": int(item["statistics"].get("viewCount", 0)),
            "likes": int(item["statistics"].get("likeCount", 0)),
            "comments": int(item["statistics"].get("commentCount", 0)),
            "fetched_at": datetime.now()
        }
        videos.append(video)
    
    collection.insert_many(videos)
    print(f"Saved {len(videos)} videos to MongoDB!")

fetch_trending_videos()