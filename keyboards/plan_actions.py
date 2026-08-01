"""
Plan Actions Keyboard

این ماژول Keyboard عملیات مربوط به پلن‌ها را می‌سازد.

گزینه‌ها:
- تغییر قیمت پلن
- تغییر عنوان پلن
- بازگشت
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_plan_actions():
    def get_plan_actions():
        """
        ساخت منوی عملیات پلن.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد عملیات قابل انجام روی پلن.
        """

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