from telethon import TelegramClient
from datetime import timezone
import json
import os
import asyncio
import random
from dotenv import load_dotenv

# Загружаем данные из .env
load_dotenv()
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_NAME = os.getenv("SESSION_NAME")


async def parse_channel(channel_username: str, limit=10):
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()

    posts = []

    async for message in client.iter_messages(channel_username, limit=limit):
        if not message.text:
            continue

        post = {
            "post_id": message.id,
            "date": message.date.astimezone(timezone.utc).isoformat(),
            "text": message.text,
            "has_media": False,        # для совместимости структуры JSON
            "media_files": [],         # пустой список
            "post_url": f"https://t.me/{channel_username}/{message.id}"
        }

        posts.append(post)

        # 🔹 пауза, чтобы снизить нагрузку на сервер
        await asyncio.sleep(random.uniform(0.1, 0.3))  # 100-300 мс

    await client.disconnect()
    return posts


def save_to_json(channel_username, posts):
    os.makedirs("data", exist_ok=True)
    with open(f"data/{channel_username}.json", "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)
