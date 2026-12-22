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
"""
Router شروع ربات.

مسئول آغاز فرآیند ورود مدیر
و فعال‌سازی مرحله دریافت رمز است.
"""

@router.message(CommandStart())
async def start_handler(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند احراز هویت مدیر.

    با اجرای دستور /start:
    - State دریافت رمز فعال می‌شود.
    - از کاربر رمز مدیریت درخواست می‌شود.

    Args:
        message (Message):
            پیام شروع کاربر.

        state (FSMContext):
            مدیریت وضعیت احراز هویت.
    """
    await state.set_state(
        AuthStates.waiting_password
    )

    await message.answer(
        "🔐 لطفاً رمز مدیریت را وارد کنید:"
    )