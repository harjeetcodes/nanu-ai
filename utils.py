import time
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Beep sound
def beep():
    try:
        import winsound
        winsound.Beep(800, 150)
    except:
        print("🔔 Beep")

# Thinking animation
def thinking_animation(msg="Thinking"):
    print(msg, end="", flush=True)
    for _ in range(3):
        time.sleep(0.4)
        print(".", end="", flush=True)
    print()

# Ask OpenAI
def askAI(question):
    thinking_animation("Thinking")
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are Nanu, a helpful AI assistant."},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {e}"

# Fetch Google News
def fetchNews(category, speak):
    urls = {
        "top": "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
        "sports": "https://news.google.com/rss/headlines/section/topic/SPORTS?hl=en-IN&gl=IN&ceid=IN:en",
        "technology": "https://news.google.com/rss/headlines/section/topic/TECHNOLOGY?hl=en-IN&gl=IN&ceid=IN:en",
        "business": "https://news.google.com/rss/headlines/section/topic/BUSINESS?hl=en-IN&gl=IN&ceid=IN:en",
        "entertainment": "https://news.google.com/rss/headlines/section/topic/ENTERTAINMENT?hl=en-IN&gl=IN&ceid=IN:en",
    }

    url = urls.get(category, urls["top"])
    speak(f"Fetching {category} news...")

    try:
        r = requests.get(url)
        soup = BeautifulSoup(r.content, "xml")
        headlines = soup.find_all("item")[:5]

        for item in headlines:
            title = item.title.text
            speak(title)
            print(title)

    except Exception as e:
        speak(f"News error: {e}")
