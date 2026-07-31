"""
Plan Keyboard

کیبورد انتخاب پلن‌ها.
"""

from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_plans_menu(
    plans: list
) -> ReplyKeyboardMarkup:
    """
    ساخت کیبورد انتخاب پلن.

    Args:
        plans (list):
            لیست پلن‌ها.

    Returns:
        ReplyKeyboardMarkup:
            کیبورد انتخاب پلن.
    """

    buttons = []

    # --------------------------------------------------
    # دکمه‌های پلن
    # --------------------------------------------------

    for plan in plans:

        buttons.append(
            [
                KeyboardButton(
                    text=plan.get(
                        "title",
                        "بدون عنوان"
                    )
                )
            ]
        )

    # --------------------------------------------------
    # دکمه‌های پایین صفحه
    # --------------------------------------------------

    buttons.append(
        [
            KeyboardButton(
                text="❌ لغو عملیات"
            ),
            KeyboardButton(
                text="🔙 بازگشت"
            )
        ]
    )

    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )