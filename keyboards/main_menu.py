"""
Main Menu Keyboard

این ماژول مسئول ساخت منوی اصلی ربات است.

منوی نمایش داده شده بر اساس نقش کاربر
تغییر می‌کند.

سطوح دسترسی:
- Admin:
    مدیریت قیمت و Backup

- Super Admin:
    علاوه بر موارد بالا:
    مدیریت صفحه اصلی
    مدیریت ادمین‌ها
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_main_menu(
    role
):
    """
    ساخت منوی اصلی بر اساس نقش کاربر.

    Args:
        role (str):
            نقش کاربر:
            - admin
            - super_admin

    Returns:
        ReplyKeyboardMarkup:
            منوی اصلی متناسب با سطح دسترسی.
    """

    keyboard = []


    # همه ادمین‌ها
    keyboard.append(
        [
            KeyboardButton(
                text="📦 مدیریت قیمت پلن‌ها"
            )
        ]
    )


    keyboard.append(
        [
            KeyboardButton(
                text="📁 بکاپ‌ها"
            )
        ]
    )


    # فقط Super Admin
    if role == "super_admin":

        keyboard.append(
            [
                KeyboardButton(
                    text="📊 مدیریت صفحه اصلی"
                )
            ]
        )

        keyboard.append(
            [
                KeyboardButton(
                    text="👥 مدیریت ادمین‌ها"
                )
            ]
        )


    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )