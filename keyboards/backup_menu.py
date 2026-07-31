from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_backup_menu():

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