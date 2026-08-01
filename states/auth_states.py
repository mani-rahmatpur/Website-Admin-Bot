"""
Authentication States

Stateهای مربوط به احراز هویت.
"""
from aiogram.fsm.state import (
    State,
    StatesGroup
)


class AuthStates(
    StatesGroup
):
    """
        Stateهای مربوط به فرآیند احراز هویت.

        این Stateها برای دریافت اطلاعات ورود
        و بررسی دسترسی مدیر استفاده می‌شوند.
        """

    waiting_password = State()
    """
       انتظار دریافت رمز عبور مدیر.
       """