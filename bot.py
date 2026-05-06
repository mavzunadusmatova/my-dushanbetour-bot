import asyncio
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN

from handlers import start, menu, places, cheap, nearby

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(menu.router)
    dp.include_router(places.router)
    dp.include_router(cheap.router)
    dp.include_router(nearby.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())