from aiogram import Router
from aiogram.types import Message
from app.core.orchestrator import handle_request

router = Router()

@router.message()
async def chat_handler(message: Message):
    response = await handle_request(
        user_id = str(message.from_user.id),
        text = message.text
    )
    await message.answer(response, parse_mode='Markdown')