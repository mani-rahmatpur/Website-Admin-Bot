from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_admin_menu():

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
                    text="⬆️ تغییر نقش"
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