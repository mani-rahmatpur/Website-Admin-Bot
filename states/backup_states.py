from aiogram.fsm.state import (
    StatesGroup,
    State
)


class BackupStates(
    StatesGroup
):

    waiting_restore_selection = State()

    waiting_restore_confirm = State()