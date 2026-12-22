"""
Homepage Keyboard States

این ماژول Stateهای مربوط به مدیریت صفحه اصلی
را برای FSM تعریف می‌کند.

استفاده:
- دریافت بخش موردنظر برای تغییر
- دریافت مقدار جدید
"""
from aiogram.fsm.state import (
    StatesGroup,
    State
)


class HomePageStates(
    StatesGroup
):
    """
        گروه Stateهای مدیریت صفحه اصلی.
        """

    # انتظار دریافت بخش صفحه اصلی
    waiting_section = State()

    # انتظار دریافت مقدار جدید
    waiting_new_price = State()