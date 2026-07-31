"""
Admin Role Keyboard
"""

from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup
)


def get_role_keyboard() -> ReplyKeyboardMarkup:
    """
    صفحه انتخاب نقش ادمین.
    """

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