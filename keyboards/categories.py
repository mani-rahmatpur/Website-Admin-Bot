from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_categories_menu():

    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🖥 هاست اشتراکی"
                ),
                KeyboardButton(
                    text="☁️ سرور مجازی"
                )
            ],
            [
                KeyboardButton(
                    text="🖥 سرور اختصاصی"
                ),
                KeyboardButton(
                    text="🏢 کولوکیشن"
                )
            ],
            [
                KeyboardButton(
                    text="🌍 دامنه"
                ),
                KeyboardButton(
                    text="🏠 صفحه اصلی سایت"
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