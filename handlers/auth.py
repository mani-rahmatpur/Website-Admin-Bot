from aiogram import Router
from aiogram.types import Message

from aiogram.fsm.context import FSMContext

from states.auth_states import AuthStates

from keyboards.main_menu import (
    get_main_menu
)

from core.auth import AuthManager


router = Router()

auth_manager = AuthManager()


@router.message(
    AuthStates.waiting_password
)
async def password_handler(
    message: Message,
    state: FSMContext
):

    password = message.text

    success, status = (
        auth_manager.verify_password(
            message.from_user.id,
            password
        )
    )

    if success:

        await state.clear()

        admin = json_manager.get_admin(
            message.from_user.id
        )

        await message.answer(
            "✅ ورود موفق",
            reply_markup=get_main_menu(
                admin["role"]
            )
        )
        return

    if status == "LOCKED":

        await message.answer(
            "⛔ حساب شما موقتاً قفل شده است"
        )

        return

    await message.answer(
        "❌ رمز اشتباه است"
    )