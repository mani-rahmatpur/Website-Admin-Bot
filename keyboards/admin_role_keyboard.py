from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_role_keyboard():

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🔑 Super Admin"
                )
            ],
            [
                KeyboardButton(
                    text="👤 Admin"
                )
            ],
            [
                KeyboardButton(
                    text="❌ لغو"
                )
            ]
        ],
        resize_keyboard=True
    )