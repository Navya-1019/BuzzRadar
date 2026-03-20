from pymongo import MongoClient
from textblob import TextBlob

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["buzzradar"]
collection = db["trending_videos"]

print("Analyzing sentiment of trending videos...")

videos = collection.find()

for video in videos:
    title = video["title"]
    
    # TextBlob analyzes the title and gives a sentiment score
    analysis = TextBlob(title)
    polarity = analysis.sentiment.polarity
    
    # polarity > 0 = positive, < 0 = negative, = 0 = neutral
    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    # Update the video in MongoDB with sentiment
    collection.update_one(
        {"_id": video["_id"]},
        {"$set": {"sentiment": sentiment, "polarity": polarity}}
    )

print("Sentiment analysis done! All videos updated in MongoDB!")