from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def language_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Русский"), KeyboardButton(text="English")]
        ],
        resize_keyboard=True
    )

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Кафе"), KeyboardButton(text="Рестораны")],
            [KeyboardButton(text="Отели")],
            [KeyboardButton(text="Дешевые"), KeyboardButton(text="Ближайшие")],
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )

# ✅ ИН ҚИСМ НАМЕРАСИД
def location_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Отправить локацию", request_location=True)],
            [KeyboardButton(text="Назад")]
        ],
        resize_keyboard=True
    )