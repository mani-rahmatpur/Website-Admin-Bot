from aiogram import Router
from aiogram.types import Message

from keyboards.categories import (
    get_categories_menu
)

router = Router()


@router.message(
    lambda msg:
    msg.text == "📦 مدیریت قیمت پلن‌ها"
)
async def prices_menu(
    message: Message
):

    await message.answer(
        "یک بخش را انتخاب کنید:",
        reply_markup=get_categories_menu()
    )