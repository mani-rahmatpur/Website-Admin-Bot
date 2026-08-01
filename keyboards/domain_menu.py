"""
Domain Menu Keyboard

این ماژول مسئول ساخت منوی انتخاب دامنه‌ها است.

بر اساس لیست پلن‌های دریافت شده،
برای هر دامنه یک دکمه ساخته می‌شود.

قابلیت‌ها:
- نمایش دامنه‌های موجود
- ایجاد چیدمان دو ستونه
- نمایش دکمه بازگشت
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_domain_menu(
    plans: list
) -> ReplyKeyboardMarkup:
    """
        ساخت Keyboard انتخاب دامنه.

        Args:
            plans (list):
                لیست دامنه‌ها و اطلاعات آن‌ها.
                هر آیتم باید شامل کلید title باشد.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد انتخاب دامنه‌ها.
        """

    keyboard = []

    row = []

    for plan in plans:

        row.append(
            KeyboardButton(
                text=plan["title"]
            )
        )

        if len(row) == 2:

            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    keyboard.append(
        [
            KeyboardButton(
                text="🔙 بازگشت"
            )
        ]
    )

    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )