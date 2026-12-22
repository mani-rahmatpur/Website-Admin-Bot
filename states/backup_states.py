"""
Backup States

Stateهای مربوط به فرآیند Backup و Restore.

شامل:
- انتخاب فایل Backup
- تایید عملیات بازگردانی
"""
from aiogram.fsm.state import (
    StatesGroup,
    State
)


class BackupStates(
    StatesGroup
):
    """
        مدیریت وضعیت‌های FSM مربوط به Backup.
        """

    waiting_restore_selection = State()
    """
    انتظار انتخاب فایل Backup برای بازگردانی.
    """

    waiting_restore_confirm = State()
    waiting_restore_confirm = State()
    """
    انتظار تایید نهایی عملیات Restore.
    """