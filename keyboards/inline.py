from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def places_list_keyboard(items, category):
    buttons = []

    for item in items:
        buttons.append([
            InlineKeyboardButton(
                text=item["name"],
                callback_data=f"{category}:{item['name']}"
            )
        ])

    buttons.append([
        InlineKeyboardButton(text="⬅ Назад", callback_data="back_to_menu")
    ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


def location_button(lat, lon):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📍 Открыть карту",
                    url=f"https://maps.google.com/?q={lat},{lon}"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Назад",
                    callback_data="back_to_list"
                )
            ]
        ]
    )