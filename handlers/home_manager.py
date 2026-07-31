from aiogram import Router
from aiogram.types import Message

from keyboards.home_menu import (
    get_home_menu
)

router = Router()


@router.message(
    lambda msg: msg.text == "📊 مدیریت صفحه اصلی"
)
async def home_manager(
    message: Message
):

    await message.answer(
        "مدیریت صفحه اصلی:",
        reply_markup=get_home_menu()
    )