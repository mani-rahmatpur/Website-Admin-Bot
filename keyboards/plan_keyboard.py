from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_plans_menu(plans):

    buttons = []

    for plan in plans:
        buttons.append(
            [
                KeyboardButton(
                    text="🔙 بازگشت"
                ),
                KeyboardButton(
                    text="❌ لغو عملیات"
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