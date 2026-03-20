# 📡 BuzzRadar — YouTube Trend Analyzer

A real-time YouTube trending video analyzer for India built with Python, MongoDB, and Streamlit.

## Features
- Fetches top 50 trending YouTube videos in India
- Stores data in MongoDB
- Sentiment analysis on video titles
- Interactive dashboard with charts and filters

## Tech Stack
- Python
- YouTube Data API v3
- MongoDB
- TextBlob (Sentiment Analysis)
- Streamlit
- Pandas

## How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your YouTube API key in `fetch_data.py`
4. Run: `python fetch_data.py`
5. Run: `python analyze.py`
6. Run: `python -m streamlit run dashboard.py`