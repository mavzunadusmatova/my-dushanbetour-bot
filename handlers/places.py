from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards.inline import places_list_keyboard, location_button
from keyboards.reply import main_menu
from data.places import places

router = Router()

# ===== MESSAGE HANDLERS =====

@router.message(F.text == "Отели")
async def hotels(message: Message):
    await message.answer(
        "Список отелей:",
        reply_markup=places_list_keyboard(places["hotels"], "hotel")
    )

@router.message(F.text == "Кафе")
async def cafes(message: Message):
    await message.answer(
        "Список кафе:",
        reply_markup=places_list_keyboard(places["cafes"], "cafe")
    )

@router.message(F.text == "Рестораны")
async def restaurants(message: Message):
    await message.answer(
        "Список ресторанов:",
        reply_markup=places_list_keyboard(places["restaurants"], "restaurant")
    )


# ===== CALLBACK: DETAIL =====

@router.callback_query(F.data.startswith("hotel:"))
async def hotel_detail(callback: CallbackQuery):
    name = callback.data.split(":")[1]

    for h in places["hotels"]:
        if h["name"] == name:
            await callback.message.delete()
            await callback.message.answer_photo(
                photo=h["image"],
                caption=f"{h['name']}\n{h['address']}",
                reply_markup=location_button(h["lat"], h["lon"])
            )


@router.callback_query(F.data.startswith("cafe:"))
async def cafe_detail(callback: CallbackQuery):
    name = callback.data.split(":")[1]

    for c in places["cafes"]:
        if c["name"] == name:
            await callback.message.delete()
            await callback.message.answer_photo(
                photo=c["image"],
                caption=f"{c['name']}\n{c['address']}",
                reply_markup=location_button(c["lat"], c["lon"])
            )


@router.callback_query(F.data.startswith("restaurant:"))
async def restaurant_detail(callback: CallbackQuery):
    name = callback.data.split(":")[1]

    for r in places["restaurants"]:
        if r["name"] == name:
            await callback.message.delete()
            await callback.message.answer_photo(
                photo=r["image"],
                caption=f"{r['name']}\n{r['address']}",
                reply_markup=location_button(r["lat"], r["lon"])
            )


# ===== BACK BUTTONS =====

@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer(
        "Меню:",
        reply_markup=main_menu()
    )


@router.callback_query(F.data == "back_to_list")
async def back_to_list(callback: CallbackQuery):
    await callback.message.delete()
    await callback.message.answer(
        "Выберите заново: Отели / Кафе / Рестораны"
    )