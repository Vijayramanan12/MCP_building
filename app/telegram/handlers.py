from aiogram import Router
from aiogram.types import Message, FSInputFile
from app.core.orchestrator import handle_request

router = Router()


async def send_response(message: Message, response: str):
    
    if isinstance(response, dict) and response.get("type") == "file":
        await message.answer_document(FSInputFile(response["path"]))
        return

    LIMIT = 4096
    chunks = [response[i:i + LIMIT] for i in range(0, len(response), LIMIT)]
    for chunk in chunks:
        await message.answer(chunk)


@router.message()
async def chat_handler(message: Message):
    response = await handle_request(
        user_id=str(message.from_user.id),
        text=message.text
    )
    await send_response(message, response)