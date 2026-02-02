import time
import requests
from telegram import Bot
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, CHECK_INTERVAL
from config import YOUTUBE_API_KEY, MRBEAST_CHANNEL_ID

bot = Bot(token=TELEGRAM_BOT_TOKEN)

# --- Function to check YouTube for the latest video ---
def check_youtube():
    url = (
        f"https://www.googleapis.com/youtube/v3/search"
        f"?key={YOUTUBE_API_KEY}"
        f"&channelId={MRBEAST_CHANNEL_ID}"
        f"&part=snippet&order=date&maxResults=1"
    )
    try:
        response = requests.get(url)
        data = response.json()

        if 'items' not in data or len(data['items']) == 0:
            return None

        latest_video = data['items'][0]['snippet']
        video_id = data['items'][0]['id'].get('videoId')
        if not video_id:
            return None

        return {
            "title": latest_video['title'],
            "url": f"https://www.youtube.com/watch?v={video_id}"
        }

    except Exception as e:
        print(f"❌ Error checking YouTube: {e}")
        return None

# --- Send Telegram alert ---
def send_alert(data):
    message = (
        f"🔥 New MrBeast video!\n\n"
        f"🎬 {data['title']}\n"
        f"🔗 {data['url']}"
    )
    bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)

# --- Main loop ---
def run():
    print("🤖 Bot loop started...")
    while True:
        result = check_youtube()
        print("Checking YouTube for new videos...")
        if result:
            send_alert(result)
        time.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    print("🤖 MrBeast YouTube Tracker Bot running...")
    run()
