"""
Admin Menu

منوی مدیریت ادمین‌ها.
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_admin_menu():
    """
        ساخت منوی مدیریت ادمین‌ها.
        """

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="📋 لیست ادمین‌ها"
                )
            ],
            [
                KeyboardButton(
                    text="➕ افزودن ادمین"
                ),
                KeyboardButton(
                    text="➖ حذف ادمین"
                )
            ],
            [
                KeyboardButton(
                    text="🔄 تغییر نقش ادمین"
                )
            ],
            [
                KeyboardButton(
                    text="🔙 بازگشت به منوی اصلی"
                )
            ]
        ],
        resize_keyboard=True
    )