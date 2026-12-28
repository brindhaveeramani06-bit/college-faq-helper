import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

if not key:
    sys.exit("No key found. Add GEMINI_API_KEY to the .env file.")

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
     
response = requests.post(
    url,
    headers={
        "Content-Type": "application/json",
        "X-goog-api-key": key,
    },
    json={
        "contents": [
            {
                "parts": [
                    {
                        "text": "Explain what an API is to a college student in two sentences."
                    }
                ]
            }
        ]
    },
    timeout=30,
)

print("Status:", response.status_code)

if response.status_code != 200:
    print(response.text)
    sys.exit()

data = response.json()
print(data["candidates"][0]["content"]["parts"][0]["text"])