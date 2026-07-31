"""
Navigation Handlers

مدیریت دکمه‌های عمومی ناوبری.
"""

from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from keyboards.categories import (
    get_categories_menu
)

router = Router()


@router.message(
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_handler(
    message: Message,
    state: FSMContext
):
    """
    بازگشت به منوی دسته‌بندی قیمت‌ها.

    این Handler:
    - State جاری را پاک می‌کند.
    - منوی دسته‌بندی سرویس‌ها را نمایش می‌دهد.
    """

    # --------------------------------------------------
    # پاک کردن State
    # --------------------------------------------------

    await state.clear()

    # --------------------------------------------------
    # نمایش منوی دسته‌بندی
    # --------------------------------------------------

    await message.answer(
        "یک بخش را انتخاب کنید:",
        reply_markup=get_categories_menu()
    )