from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy.future import select

from db import async_session_maker, get_or_create_user

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    async with async_session_maker() as session:
        user = await get_or_create_user(session, message.from_user.id, message.from_user.username)
        await message.answer(
            f"Привет, {message.from_user.full_name}!\n\n"
            f"Баланс: {user.stars_balance} Stars\n"
            "Команды:\n"
            "• /ask — задать вопрос AI\n"
            "• /summarize <video_id> — суммаризовать YouTube\n"
            "• /news — последние новости из RSS\n"
            "• /buy — пополнить баланс звёздами"
        )
