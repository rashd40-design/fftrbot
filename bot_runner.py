import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN

from handlers.finance import router as finance_router
from handlers.admin import router as admin_router

from database.db import init_db
from database.wallet import init_wallet_db


logging.basicConfig(level=logging.INFO)


async def main():

    await init_db()

    await init_wallet_db()

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(
            parse_mode=ParseMode.HTML
        )
    )

    dp = Dispatcher()


    # المالية أولاً حتى تستقبل زر money
    dp.include_router(finance_router)

    # الإدارة بعدها
    dp.include_router(admin_router)


    print("✅ البوت يعمل...")


    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())