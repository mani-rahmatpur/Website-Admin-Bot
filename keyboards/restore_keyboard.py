from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_restore_keyboard(backups):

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