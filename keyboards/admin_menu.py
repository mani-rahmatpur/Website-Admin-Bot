"""
Admin Menu Keyboard

این ماژول مسئول ساخت منوی مدیریت ادمین‌ها است.

گزینه‌های این منو:
- نمایش لیست ادمین‌ها
- افزودن ادمین جدید
- حذف ادمین
- تغییر نقش ادمین
- بازگشت به منوی قبلی
"""
from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton
)


def get_admin_menu():
    """
       ساخت منوی مدیریت ادمین‌ها.

       این تابع دکمه‌های مربوط به مدیریت کاربران
       مدیریتی ربات را ایجاد کرده و به صورت
       ReplyKeyboardMarkup برمی‌گرداند.

       Returns:
           ReplyKeyboardMarkup:
               کیبورد منوی مدیریت ادمین‌ها.
       """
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
                    text="🔄 تغییر نقش ادمین"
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