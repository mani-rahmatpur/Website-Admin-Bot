from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_main_menu(
    role
):
    """
        ساخت منوی اصلی متناسب با نقش ادمین.

        Args:
            role (str):
                نقش کاربر.

        Returns:
            ReplyKeyboardMarkup
        """

    keyboard = []


    # همه ادمین‌ها
    keyboard.append(
        [
            KeyboardButton(
                text="📦 مدیریت قیمت پلن‌ها"
            )
        ]
    )


    keyboard.append(
        [
            KeyboardButton(
                text="📁 بکاپ‌ها"
            )
        ]
    )


    # فقط Super Admin
    if role == "super_admin":

        keyboard.append(
            [
                KeyboardButton(
                    text="📊 مدیریت صفحه اصلی"
                )
            ]
        )

        keyboard.append(
            [
                KeyboardButton(
                    text="👥 مدیریت ادمین‌ها"
                )
            ]
        )


    return ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )