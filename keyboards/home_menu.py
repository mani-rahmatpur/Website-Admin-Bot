from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_home_menu():

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="✏️ تغییر عنوان سایت"
                )
            ],
            [
                KeyboardButton(
                    text="📝 تغییر توضیحات سایت"
                )
            ],
            [
                KeyboardButton(
                    text="🖼 تغییر تصویر هدر"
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