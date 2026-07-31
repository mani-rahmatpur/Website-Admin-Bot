from aiogram.fsm.state import (
    StatesGroup,
    State
)


class HomePageStates(
    StatesGroup
):

    waiting_section = State()

    waiting_new_price = State()