from aiogram import Router, F
from aiogram.types import Message
from data.places import places
from keyboards.inline import places_list_keyboard

router = Router()

@router.message(F.text == "Дешевые")
async def cheap_menu(message: Message):
    await message.answer("Выберите категорию: Отели / Кафе / Рестораны")

@router.message(F.text == "Отели")
async def cheap_hotels(message: Message):
    sorted_hotels = sorted(places["hotels"], key=lambda x: x["price"])[:5]

    await message.answer(
        "Дешевые отели:",
        reply_markup=places_list_keyboard(sorted_hotels, "hotel")
    )