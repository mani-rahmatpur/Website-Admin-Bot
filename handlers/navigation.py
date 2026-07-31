from aiogram import Router
from aiogram.types import Message

from aiogram.fsm.context import FSMContext

from keyboards.categories import (
    get_categories_menu
)

router = Router()


@router.message(
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_handler(
    message: Message,
    state: FSMContext
):

    await state.clear()

    await message.answer(
        "یک بخش را انتخاب کنید:",
        reply_markup=get_categories_menu()
    )