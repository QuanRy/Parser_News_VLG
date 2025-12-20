import asyncio
from parser.telegram_parser import parse_channel, save_to_json

CHANNEL = "volgograd_smi"  # ТЭГ канала для парсинга
LIMIT = 10                 # Кол-во необходимых постов

async def main():
    posts = await parse_channel(CHANNEL, limit=LIMIT)
    save_to_json(CHANNEL, posts)
    print(f"Сохранено постов: {len(posts)}")

asyncio.run(main())
