from aiogram import Router, F
from aiogram.types import Message
from keyboards.reply import location_keyboard
from data.places import places
import math

router = Router()

def distance(lat1, lon1, lat2, lon2):
    return math.sqrt((lat1 - lat2)**2 + (lon1 - lon2)**2)

@router.message(F.text == "Ближайшие")
async def ask_location(message: Message):
    await message.answer(
        "Отправьте локацию",
        reply_markup=location_keyboard()
    )

@router.message(F.location)
async def find_nearest(message: Message):
    user_lat = message.location.latitude
    user_lon = message.location.longitude

    sorted_places = sorted(
        places["cafes"],
        key=lambda x: distance(user_lat, user_lon, x["lat"], x["lon"])
    )[:5]

    names = "\n".join([p["name"] for p in sorted_places])

    await message.answer(f"Ближайшие кафе:\n{names}")