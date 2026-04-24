from aiogram import Router
from aiogram.types import Message, FSInputFile
from app.core.orchestrator import handle_request
import os

router = Router()


async def send_response(message: Message, response: str):
    
    if isinstance(response, dict) and response.get("type") == "file":
        file_path = response["path"]
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            max_size = 20 * 1024 * 1024  # 20 MB
            if file_size > max_size:
                file_size_mb = file_size / (1024 * 1024)
                await message.answer(f"File is too large to send ({file_size_mb:.2f} MB). Maximum allowed is {max_size / (1024 * 1024)} MB.")
                return
            await message.answer_document(FSInputFile(file_path))
        else:
            await message.answer("File not found.")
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