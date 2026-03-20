import streamlit as st
from pymongo import MongoClient
import pandas as pd

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["buzzradar"]
collection = db["trending_videos"]

# Load data
data = list(collection.find())
df = pd.DataFrame(data)
df = df.drop_duplicates(subset="video_id").reset_index(drop=True)

# Page config
st.set_page_config(page_title="BuzzRadar", page_icon="📡", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .main { background-color: #0f0f0f; }
    .metric-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        padding: 20px;
        border-radius: 15px;
        border-left: 4px solid #e94560;
        margin: 10px 0;
    }
    .video-card {
        background: linear-gradient(135deg, #1a1a2e, #16213e);
        padding: 15px;
        border-radius: 10px;
        margin: 8px 0;
        border-left: 3px solid #0f3460;
    }
    .positive { color: #00ff88; font-weight: bold; }
    .negative { color: #ff4444; font-weight: bold; }
    .neutral { color: #ffaa00; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<h1 style='text-align: center; color: #e94560; font-size: 3em;'>
📡 BuzzRadar
</h1>
<p style='text-align: center; color: #aaaaaa; font-size: 1.2em;'>
Real-time YouTube Trend Analyzer for India 🇮🇳
</p>
""", unsafe_allow_html=True)

st.divider()

# Top metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("🎬 Videos Tracked", len(df))
col2.metric("👁️ Total Views", f"{df['views'].sum():,}")
col3.metric("👍 Total Likes", f"{df['likes'].sum():,}")
col4.metric("💬 Total Comments", f"{df['comments'].sum():,}")

st.divider()

# Sidebar filters
st.sidebar.title("🎛️ Filters")
sentiment_filter = st.sidebar.multiselect(
    "Filter by Sentiment",
    options=["Positive", "Negative", "Neutral"],
    default=["Positive", "Negative", "Neutral"]
)
min_views = st.sidebar.slider("Minimum Views", 0, int(df["views"].max()), 0, step=100000)

# Search
st.subheader("🔍 Search Videos")
search = st.text_input("Search by title or channel name")

# Apply filters
filtered_df = df[
    (df["sentiment"].isin(sentiment_filter)) &
    (df["views"] >= min_views)
]
if search:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search, case=False) |
        filtered_df["channel"].str.contains(search, case=False)
    ]

st.divider()

# Top 10 trending
st.subheader("🔥 Top 10 Trending Right Now")
for idx, (i, row) in enumerate(df.nlargest(10, "views").iterrows()):
    sentiment_color = "positive" if row["sentiment"] == "Positive" else "negative" if row["sentiment"] == "Negative" else "neutral"
    st.markdown(f"""
    <div class="video-card">
        <b>#{idx+1} {row['title']}</b><br>
        📺 {row['channel']} &nbsp;|&nbsp; 
        👁️ {row['views']:,} views &nbsp;|&nbsp; 
        👍 {row['likes']:,} likes &nbsp;|&nbsp; 
        💬 {row['comments']:,} comments &nbsp;|&nbsp;
        <span class="{sentiment_color}">● {row['sentiment']}</span>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# All videos table
st.subheader("📋 All Trending Videos")
display_df = filtered_df[["title", "channel", "views", "likes", "comments", "sentiment"]].reset_index(drop=True)
st.dataframe(display_df, width=1400)

st.divider()

# Charts row
col1, col2 = st.columns(2)

with col1:
    st.subheader("😊 Sentiment Breakdown")
    sentiment_counts = df["sentiment"].value_counts()
    st.bar_chart(sentiment_counts, color="#e94560")

with col2:
    st.subheader("🏆 Top Channels by Views")
    top_channels = df.groupby("channel")["views"].sum().sort_values(ascending=False).head(10)
    st.bar_chart(top_channels, color="#0f3460")

st.divider()

# Views vs Likes
st.subheader("📊 Views vs Likes Correlation")
st.scatter_chart(df[["views", "likes"]])

st.divider()

# Most commented
st.subheader("💬 Most Commented Videos")
top_comments = df.nlargest(10, "comments")[["title", "comments"]].set_index("title")
st.bar_chart(top_comments, color="#e94560")

st.divider()
st.markdown("<p style='text-align:center; color:#555;'>Built with ❤️ by Navya | BuzzRadar 📡</p>", unsafe_allow_html=True)