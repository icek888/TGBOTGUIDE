import asyncio
import logging
import os

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.fsm.storage.redis import RedisStorage
from dotenv import load_dotenv

from db import async_session_maker, init_db
from handlers import admin, ask, pay, start
from middlewares.auth import AuthMiddleware

load_dotenv()

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
storage = RedisStorage.from_url(REDIS_URL)
dp = Dispatcher(storage=storage)

# Middlewares
dp.message.middleware(AuthMiddleware())
dp.callback_query.middleware(AuthMiddleware())

# Routers
dp.include_routers(start.router, pay.router, ask.router, admin.router)


async def main():
    await init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
