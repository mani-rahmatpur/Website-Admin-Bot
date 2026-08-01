"""
Restore Keyboard

این ماژول مسئول ساخت Keyboard انتخاب Backup
برای عملیات بازگردانی است.

قابلیت‌ها:
- نمایش لیست Backupهای موجود
- محدود کردن نمایش به ۱۰ مورد آخر
- نمایش دکمه بازگشت
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_restore_keyboard(backups):
    """
        ساخت Keyboard انتخاب Backup.

        Args:
            backups (list):
                لیست Backupهای موجود.
                هر آیتم باید شامل کلید name باشد.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد انتخاب Backup برای Restore.
        """

    buttons = []

    for backup in backups[:10]:

        buttons.append(
            [
                KeyboardButton(
                    text=backup["name"]
                )
            ]
        )


    buttons.append(
        [
            KeyboardButton(
                text="🔙 بازگشت"
            )
        ]
    )


    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )