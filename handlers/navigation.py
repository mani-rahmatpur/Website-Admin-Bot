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


"""
Navigation Handlers

مدیریت دکمه‌های عمومی ناوبری.
"""

from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from keyboards.main_menu import (
    get_main_menu
)

from core.permissions import (
    get_user_role
)


router = Router()


# =========================================================
# Global Back Handler
# =========================================================

@router.message(
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_handler(
    message: Message,
    state: FSMContext
):
    """
    بازگشت عمومی به منوی اصلی مدیریت.

    وظایف:
    - پاک کردن State فعال
    - تشخیص نقش کاربر
    - نمایش منوی مناسب
    """

    # --------------------------------------------------
    # پاک کردن FSM
    # --------------------------------------------------
    print("GLOBAL BACK HANDLER FIRED")

    await state.clear()


    # --------------------------------------------------
    # دریافت نقش کاربر
    # --------------------------------------------------

    role = get_user_role(
        message.from_user.id
    )


    # --------------------------------------------------
    # نمایش منوی اصلی
    # --------------------------------------------------

    await message.answer(
        "🏠 منوی اصلی:",
        reply_markup=get_main_menu(
            role
        )
    )