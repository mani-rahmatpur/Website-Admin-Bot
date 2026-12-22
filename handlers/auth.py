"""
Authentication Handlers

این فایل مسئول احراز هویت ادمین‌ها است.
"""

from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.auth_states import AuthStates

from keyboards.main_menu import (
    get_main_menu
)

from core.auth import (
    AuthManager
)

from core.permissions import (
    get_user_role
)


router = Router()

# --------------------------------------------------
# Authentication Manager
# --------------------------------------------------

auth_manager = AuthManager()

@router.message(
    AuthStates.waiting_password
)
async def password_handler(
    message: Message,
    state: FSMContext
):
    """
    بررسی رمز عبور ادمین.

    مراحل:
    1- دریافت رمز عبور.
    2- اعتبارسنجی توسط AuthManager.
    3- پاک کردن State در صورت موفقیت.
    4- نمایش منوی اصلی متناسب با نقش کاربر.
    """

    # --------------------------------------------------
    # دریافت رمز عبور
    # --------------------------------------------------

    password = message.text

    # --------------------------------------------------
    # بررسی رمز عبور
    # --------------------------------------------------

    success, status = auth_manager.verify_password(
        message.from_user.id,
        password
    )

    # --------------------------------------------------
    # ورود موفق
    # --------------------------------------------------

    if success:

        await state.clear()

        role = get_user_role(
            message.from_user.id
        )

        await message.answer(
            "✅ ورود با موفقیت انجام شد.",
            reply_markup=get_main_menu(
                role
            )
        )

        return

    # --------------------------------------------------
    # حساب قفل شده است
    # --------------------------------------------------

    if status == "LOCKED":

        await message.answer(
            "⛔ حساب شما به دلیل ورودهای ناموفق، موقتاً قفل شده است."
        )

        return

    # --------------------------------------------------
    # رمز عبور اشتباه
    # --------------------------------------------------

    await message.answer(
        "❌ رمز عبور وارد شده صحیح نیست."
    )