"""
Confirm Keyboard

این ماژول مسئول ساخت Keyboard تایید عملیات است.

کاربرد:
- تایید عملیات بازگردانی Backup
- لغو عملیات جاری

این Keyboard معمولاً در مراحل حساس
که نیاز به تایید مدیر دارند استفاده می‌شود.
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_confirm_keyboard():
    """
        ساخت Keyboard تایید عملیات.

        این تابع دکمه‌های تایید و لغو را ایجاد کرده
        و به صورت ReplyKeyboardMarkup برمی‌گرداند.

        گزینه‌ها:
            - ✅ تایید بازگردانی:
                تایید اجرای عملیات Restore

            - ❌ لغو:
                توقف عملیات جاری

        Returns:
            ReplyKeyboardMarkup:
                کیبورد تایید یا لغو عملیات.
        """

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="✅ تایید بازگردانی"
                ),
                KeyboardButton(
                    text="❌ لغو"
                )
            ]
        ],
        resize_keyboard=True
    )