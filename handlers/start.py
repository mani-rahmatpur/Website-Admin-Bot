"""
Start Handler

شروع فرآیند احراز هویت ادمین.
"""
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from states.auth_states import AuthStates

router = Router()


@router.message(CommandStart())
async def start_handler(
    message: Message,
    state: FSMContext
):
    await state.set_state(
        AuthStates.waiting_password
    )

    await message.answer(
        "🔐 لطفاً رمز مدیریت را وارد کنید:"
    )