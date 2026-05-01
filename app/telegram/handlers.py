from aiogram import Router
from aiogram.types import Message, FSInputFile
from aiogram.filters import Command
from app.core.orchestrator import handle_request
from app.memory.store import clear_memory
import os

router = Router()


async def send_response(message: Message, response):

    if isinstance(response, dict) and response.get("type") == "file":
        file_path = response["path"]
        if os.path.exists(file_path):
            file_size = os.path.getsize(file_path)
            max_size = 20 * 1024 * 1024  # 20 MB
            if file_size > max_size:
                file_size_mb = file_size / (1024 * 1024)
                await message.answer(f"File is too large to send ({file_size_mb:.2f} MB). Max allowed is 20 MB.")
                return
            await message.answer_document(FSInputFile(file_path))
        else:
            await message.answer("File not found.")
        return

    LIMIT = 4096
    chunks = [response[i:i + LIMIT] for i in range(0, len(response), LIMIT)]
    for chunk in chunks:
        await message.answer(chunk)


@router.message(Command("reset"))
async def reset_handler(message: Message):
    user_id = str(message.from_user.id)
    clear_memory(user_id)
    await message.answer("Memory cleared. Starting fresh!")


@router.message()
async def chat_handler(message: Message):
    response = await handle_request(
        user_id=str(message.from_user.id),
        text=message.text
    )
    await send_response(message, response)
