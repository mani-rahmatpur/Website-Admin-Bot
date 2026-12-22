"""
Admin Role Keyboard

این ماژول مسئول ساخت Keyboard انتخاب نقش ادمین است.

کاربرد:
- انتخاب نقش Super Admin
- انتخاب نقش Admin
- لغو عملیات انتخاب نقش

این Keyboard معمولاً هنگام افزودن
یا مدیریت نقش ادمین‌ها استفاده می‌شود.
"""

from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup
)


def get_role_keyboard() -> ReplyKeyboardMarkup:
    """
    ساخت Keyboard انتخاب نقش ادمین.

    این تابع گزینه‌های مربوط به نقش‌های
    مدیریتی را ایجاد کرده و به صورت
    ReplyKeyboardMarkup برمی‌گرداند.

    گزینه‌ها:
        - 🔑 Super Admin:
            نقش دسترسی کامل مدیریتی

        - 👤 Admin:
            نقش مدیریت معمولی

        - ❌ لغو:
            لغو فرآیند انتخاب نقش

    Returns:
        ReplyKeyboardMarkup:
            کیبورد انتخاب نقش ادمین.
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