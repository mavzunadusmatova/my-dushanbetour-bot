from aiogram import Router, F
from aiogram.types import Message
from keyboards.reply import main_menu

router = Router()

@router.message(F.text.in_(["Русский", "English"]))
async def set_language(message: Message):
    await message.answer(
        "Меню:",
        reply_markup=main_menu()
    )