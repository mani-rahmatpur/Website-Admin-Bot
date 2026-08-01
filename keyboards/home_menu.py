"""
Home Menu Keyboard

این ماژول مسئول ساخت منوی مدیریت صفحه اصلی سایت است.

گزینه‌ها:
- تغییر عنوان سایت
- تغییر توضیحات سایت
- بازگشت
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_home_menu():
    """
        ساخت منوی مدیریت صفحه اصلی.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد عملیات صفحه اصلی سایت.
        """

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
                    text="🔙 بازگشت"
                )
            ]
        ],
        resize_keyboard=True
    )