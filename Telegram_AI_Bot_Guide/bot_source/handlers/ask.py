from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from db import async_session_maker, get_or_create_user, RequestLog
from services.ai import ask_llm
from services.balance import charge_request
from services.news import fetch_allowed_rss
from services.youtube import get_allowed_transcript

router = Router()

COSTS = {
    "ask": 5,
    "summarize": 15,
    "news": 3,
}


@router.message(Command("ask"))
async def cmd_ask(message: Message):
    query = message.text.replace("/ask", "").strip()
    if not query:
        await message.answer("Напишите вопрос после /ask")
        return

    async with async_session_maker() as session:
        user = await get_or_create_user(session, message.from_user.id)
        if not await charge_request(session, user, COSTS["ask"]):
            await message.answer("Недостаточно Stars. Пополните баланс: /buy")
            return
        log = RequestLog(telegram_id=user.telegram_id, source="ask", cost=COSTS["ask"])
        session.add(log)
        await session.commit()

    await message.answer("Думаю...")
    answer = await ask_llm(query)
    await message.answer(answer[:4000])


@router.message(Command("summarize"))
async def cmd_summarize(message: Message):
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2:
        await message.answer("Используйте: /summarize <video_id или ссылка>")
        return
    video_id = parts[1]

    async with async_session_maker() as session:
        user = await get_or_create_user(session, message.from_user.id)
        if not await charge_request(session, user, COSTS["summarize"]):
            await message.answer("Недостаточно Stars. Пополните баланс: /buy")
            return

    await message.answer("Забираю транскрипт...")
    transcript = await get_allowed_transcript(video_id)
    if not transcript:
        await message.answer("Не удалось получить транскрипт. Возможно, видео недоступно или не в белом списке.")
        return

    summary = await ask_llm(f"Суммаризуй это видео:\n\n{transcript[:3000]}")
    async with async_session_maker() as session:
        log = RequestLog(telegram_id=user.telegram_id, source="summarize", cost=COSTS["summarize"])
        session.add(log)
        await session.commit()
    await message.answer(summary[:4000])


@router.message(Command("news"))
async def cmd_news(message: Message):
    async with async_session_maker() as session:
        user = await get_or_create_user(session, message.from_user.id)
        if not await charge_request(session, user, COSTS["news"]):
            await message.answer("Недостаточно Stars. Пополните баланс: /buy")
            return

    items = await fetch_allowed_rss(limit=5)
    if not items:
        await message.answer("Нет доступных новостей.")
        return

    prompt = "Кратко перескажи главное из этих новостей:\n" + "\n".join(items)
    summary = await ask_llm(prompt[:4000])
    async with async_session_maker() as session:
        log = RequestLog(telegram_id=user.telegram_id, source="news", cost=COSTS["news"])
        session.add(log)
        await session.commit()
    await message.answer(summary[:4000])


@router.message(F.text)
async def fallback_text(message: Message):
    await message.answer("Я понимаю команды:\n/ask, /summarize, /news, /buy, /start")
