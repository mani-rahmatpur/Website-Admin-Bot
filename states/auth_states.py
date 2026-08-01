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

    waiting_password = State()