from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from keyboards.plan_actions import (
    get_plan_actions
)

from keyboards.main_menu import (
    get_main_menu
)

from keyboards.categories import (
    get_categories_menu
)

from core.backup_manager import (
    BackupManager
)

from core.logger import (
    ChangeLogger
)

from states.price_states import (
    PriceStates
)

from keyboards.plan_keyboard import (
    get_plans_menu
)

from config.prices_config import (
    PRICE_FILES
)

from core.json_manager import (
    JsonManager
)

from core.permissions import (
    get_user_role
)

router = Router()

json_manager = JsonManager(
    "assets/json"
)

backup_manager = BackupManager(
    "assets/json",
    "backups"
)

change_logger = ChangeLogger()


@router.message(
    lambda msg: msg.text == "❌ لغو عملیات"
)
async def cancel_operation(
    message: Message,
    state: FSMContext
):

    await state.clear()

    role = get_user_role(
        message.from_user.id
    )

    await message.answer(
        "✅ عملیات لغو شد",
        reply_markup=get_main_menu(
            role
        )
    )


@router.message(
    PriceStates.waiting_new_price,
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_to_plans(
    message: Message,
    state: FSMContext
):

    await state.clear()

    await message.answer(
        "یک بخش را انتخاب کنید:",
        reply_markup=get_categories_menu()
    )


@router.message(
    lambda msg: msg.text in PRICE_FILES
)
async def show_price_category(
    message: Message,
    state: FSMContext
):

    file_name = PRICE_FILES[
        message.text
    ]

    plans = json_manager.load_json(
        file_name
    )

    if not plans:
        await message.answer(
            "❌ اطلاعات پلن‌ها یافت نشد."
        )

        return

    if not plans:

        await message.answer(
            "❌ اطلاعاتی پیدا نشد."
        )

        return

    if file_name == "data.json":

        plans = plans.get(
            "plans",
            []
        )

    await state.update_data(
        file_name=file_name
    )

    await state.set_state(
        PriceStates.waiting_plan_selection
    )

    await message.answer(
        "لطفاً یک پلن را انتخاب کنید:",
        reply_markup=get_plans_menu(
            plans
        )
    )


@router.message(
    PriceStates.waiting_plan_selection
)
async def select_plan(
    message: Message,
    state: FSMContext
):
    data = await state.get_data()

    file_name = data.get(
        "file_name"
    )

    if not file_name:
        await state.clear()

        await message.answer(
            "❌ اطلاعات جلسه یافت نشد.",
            reply_markup=get_categories_menu()
        )

        return

    plans = json_manager.load_json(
        file_name
    )

    if file_name == "data.json":

        plans = plans["plans"]

    selected_plan = None

    for plan in plans:

        if plan["title"] == message.text:

            selected_plan = plan

            break

    if not selected_plan:

        await message.answer(
            "❌ پلن پیدا نشد"
        )

        return

    await state.update_data(
        item_id=selected_plan["id"]
    )

    await state.set_state(
        PriceStates.waiting_new_price
    )

    await message.answer(
        f"پلن: {selected_plan['title']}\n\n"
        f"قیمت فعلی: {selected_plan['price']}\n\n"
        f"قیمت جدید را وارد کنید:"
    )


@router.message(
    PriceStates.waiting_new_price
)
async def save_new_price(
    message: Message,
    state: FSMContext
):

    new_price = (
        message.text
        .replace(",", "")
        .strip()
    )

    if not new_price.isdigit():

        await message.answer(
            "❌ فقط عدد وارد کنید"
        )

        return

    data = await state.get_data()

    file_name = data["file_name"]

    item_id = data.get(
        "item_id"
    )

    if item_id is None:
        await state.clear()

        await message.answer(
            "❌ شناسه پلن یافت نشد.",
            reply_markup=get_categories_menu()
        )

        return

    backup_manager.create_backup(
        file_name
    )

    result = json_manager.update_price(
        file_name,
        item_id,
        new_price
    )

    if not result:

        await message.answer(
            "❌ خطا در ذخیره قیمت"
        )

        return

    change_logger.log_change(
        admin_id=message.from_user.id,
        admin_name=message.from_user.full_name,
        file_name=file_name,
        plan_id=item_id,
        old_price=result["old_price"],
        new_price=result["new_price"]
    )

    await state.clear()

    # --------------------------------------------------
    # دریافت نقش ادمین
    # --------------------------------------------------

    role = get_user_role(
        message.from_user.id
    )

    # --------------------------------------------------
    # پایان عملیات
    # --------------------------------------------------

    await message.answer(
        f"✅ قیمت بروزرسانی شد\n\n"
        f"قدیم: {result['old_price']}\n"
        f"جدید: {result['new_price']}\n\n"
        f"📦 Backup ثبت شد\n"
        f"📝 Log ثبت شد",
        reply_markup=get_main_menu(
            role
        )
    )
