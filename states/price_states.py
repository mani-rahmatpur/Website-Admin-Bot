from aiogram.fsm.state import (
    StatesGroup,
    State
)


class PriceStates(
    StatesGroup
):

    waiting_plan_selection = State()

    waiting_action_selection = State()

    waiting_new_price = State()

    waiting_new_title = State()