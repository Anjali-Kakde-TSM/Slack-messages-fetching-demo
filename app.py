import streamlit as st
import requests
import time
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

SLACK_TOKEN = os.getenv("SLACK_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")

def fetch_messages():
    url = "https://slack.com/api/conversations.history"
    headers = {"Authorization": f"Bearer {SLACK_TOKEN}"}

    params = {
        "channel": CHANNEL_ID,
        "limit": 50
    }

    response = requests.get(url, headers=headers, params=params)
    return response.json()

st.title("📩 Slack Message Fetcher (REST API Polling)")

# Check secrets
if not SLACK_TOKEN or not CHANNEL_ID:
    st.error("Environment variables SLACK_TOKEN or CHANNEL_ID not found in .env file")
else:
    st.success("Connected to Slack API successfully!")

    # Manual refresh button
    if st.button("🔄 Fetch Latest Messages"):
        data = fetch_messages()

        if data.get("ok"):
            st.write("### Latest Messages:")

            for msg in data["messages"]:
                user = msg.get("user", "System")
                text = msg.get("text", "")
                ts = msg.get("ts")

                st.write(f"**User:** {user}  \n{text}  \n*Timestamp:* {ts}")
        else:
            st.error(data)
