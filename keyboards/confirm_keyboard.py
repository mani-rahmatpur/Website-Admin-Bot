from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_confirm_keyboard():

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="✅ تایید بازگردانی"
                ),
                KeyboardButton(
                    text="❌ لغو"
                )
            ]
        ],
        resize_keyboard=True
    )