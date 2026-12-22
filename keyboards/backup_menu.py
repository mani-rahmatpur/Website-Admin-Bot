"""
Backup Menu Keyboard

این ماژول مسئول ساخت منوی مربوط به مدیریت Backup است.

گزینه‌های این منو:
- ایجاد بکاپ کامل
- مشاهده لیست بکاپ‌ها
- بازگردانی بکاپ
- بازگشت به منوی قبلی
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_backup_menu():
    """
        ساخت Keyboard منوی Backup.

        این تابع دکمه‌های مربوط به عملیات Backup
        را ایجاد کرده و به صورت ReplyKeyboardMarkup
        برمی‌گرداند.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد منوی مدیریت Backup.
        """

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="📦 ساخت بکاپ کامل"
                )
            ],
            [
                KeyboardButton(
                    text="📋 مشاهده بکاپ‌ها"
                )
            ],
            [
                KeyboardButton(
                    text="♻️ بازگردانی بکاپ"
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