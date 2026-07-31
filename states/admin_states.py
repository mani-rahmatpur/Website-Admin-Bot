from aiogram.fsm.state import (
    StatesGroup,
    State
)


class AdminStates(
    StatesGroup
):

    waiting_admin_id = State()

    waiting_admin_name = State()

    waiting_admin_role = State()

    waiting_remove_admin = State()

    waiting_change_role_admin = State()

    waiting_new_role = State()