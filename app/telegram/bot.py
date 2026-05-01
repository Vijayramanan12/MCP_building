import asyncio
from aiogram import Bot, Dispatcher
from app.config import TELEGRAM_BOT_TOKEN
from app.telegram.handlers import router
from app.services.tool_executor import close_session

async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(router)
    print("Bot is running...")

    try:
        await dp.start_polling(bot)
    finally:
        await close_session()
        print("MCP server stopped.")

if __name__ == "__main__":
    asyncio.run(main())
