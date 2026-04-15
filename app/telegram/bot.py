import asyncio
from aiogram import Bot, Dispatcher
from app.config import TELEGRAM_BOT_TOKEN
from app.telegram.handlers import router

async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()
    
    dp.include_router(router)
    print("Bot is running...")
    await dp.start_polling(bot)
    
if __name__ == "__main__":
    asyncio.run(main())