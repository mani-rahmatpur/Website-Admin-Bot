from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_plan_actions():

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="💰 تغییر قیمت"
                )
            ],
            [
                KeyboardButton(
                    text="✏️ تغییر عنوان"
                )
            ],
            [
                KeyboardButton(
                    text="🔙 بازگشت"
                )
            ]
        ],
        resize_keyboard=True
    )