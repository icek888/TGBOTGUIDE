from aiogram import BaseMiddleware
from aiogram.types import Message, CallbackQuery
from db import async_session_maker, get_or_create_user


class AuthMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        user = getattr(event, "from_user", None)
        if user:
            async with async_session_maker() as session:
                await get_or_create_user(session, user.id, user.username)
        return await handler(event, data)
