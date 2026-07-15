from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.future import select

from db import async_session_maker, User

router = Router()
ADMIN_IDS = [int(x) for x in __import__("os").getenv("ADMIN_IDS", "").split(",") if x]


@router.message(Command("stats"))
async def cmd_stats(message: Message):
    if message.from_user.id not in ADMIN_IDS:
        return
    async with async_session_maker() as session:
        result = await session.execute(select(User))
        users = result.scalars().all()
        total_balance = sum(u.stars_balance for u in users)
        await message.answer(f"Пользователей: {len(users)}\nВсего Stars: {total_balance}")
