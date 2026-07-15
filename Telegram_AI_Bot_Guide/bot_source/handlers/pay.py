from aiogram import Router, F
from aiogram.types import LabeledPrice, Message, PreCheckoutQuery

from db import async_session_maker, get_or_create_user

router = Router()

PACKAGES = {
    "stars_100": 100,
    "stars_500": 500,
    "stars_1500": 1500,
}


@router.callback_query(F.data.startswith("buy_"))
async def send_invoice(callback):
    amount = int(callback.data.split("_")[1])
    await callback.bot.send_invoice(
        chat_id=callback.message.chat.id,
        title=f"{amount} Stars",
        description="Пополнение баланса AI-бота",
        payload=f"stars_{amount}",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label=f"{amount} Stars", amount=amount)],
    )


@router.pre_checkout_query()
async def checkout_handler(pre_checkout: PreCheckoutQuery):
    await pre_checkout.answer(ok=True)


@router.message(F.successful_payment)
async def payment_success(message: Message):
    payload = message.successful_payment.invoice_payload
    if payload in PACKAGES:
        amount = PACKAGES[payload]
        async with async_session_maker() as session:
            user = await get_or_create_user(session, message.from_user.id)
            user.stars_balance += amount
            await session.commit()
        await message.answer(f"Баланс пополнен на {amount} Stars!")
    else:
        await message.answer("Неизвестный пакет. Обратитесь к админу.")
