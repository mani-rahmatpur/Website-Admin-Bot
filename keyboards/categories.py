"""
Categories Menu Keyboard

این ماژول مسئول ساخت منوی دسته‌بندی‌های
مدیریت محصولات و بخش‌های مختلف سایت است.

گزینه‌های موجود:
- هاست اشتراکی
- سرور مجازی
- سرور اختصاصی
- کولوکیشن
- دامنه
- صفحه اصلی سایت
- بازگشت
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_categories_menu():
    """
        ساخت Keyboard دسته‌بندی‌ها.

        این تابع منوی اصلی انتخاب دسته مدیریتی
        را ایجاد کرده و به صورت ReplyKeyboardMarkup
        برمی‌گرداند.

        Returns:
            ReplyKeyboardMarkup:
                کیبورد شامل دسته‌بندی‌های قابل مدیریت.
        """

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