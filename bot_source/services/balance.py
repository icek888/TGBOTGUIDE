from datetime import datetime

from db import User


async def charge_request(session, user: User, cost: int) -> bool:
    if user.subscription_until and user.subscription_until > datetime.utcnow():
        return True
    if user.stars_balance >= cost:
        user.stars_balance -= cost
        await session.commit()
        return True
    return False
