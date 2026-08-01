from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_domain_menu(
    plans: list
) -> ReplyKeyboardMarkup:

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