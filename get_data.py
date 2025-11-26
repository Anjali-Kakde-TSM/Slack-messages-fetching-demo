import os
from dotenv import load_dotenv
import requests

# Load environment variables
load_dotenv()

TOKEN = os.getenv("SLACK_TOKEN")
CHANNEL = os.getenv("CHANNEL_ID")

url = "https://slack.com/api/conversations.history"
headers = {"Authorization": f"Bearer {TOKEN}"}

res = requests.get(url, headers=headers, params={"channel": CHANNEL})
print(res.json())
