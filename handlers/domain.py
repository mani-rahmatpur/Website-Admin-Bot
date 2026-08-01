"""
Domain Handler

این ماژول مسئول مدیریت قیمت دامنه‌ها است.

وظایف:
- نمایش لیست دامنه‌ها
- انتخاب دامنه
- دریافت قیمت جدید
- ایجاد Backup قبل از تغییر
- ثبت Log تغییرات
"""
from aiogram import Router
from aiogram.types import Message

from core.backup_manager import (
    BackupManager
)

from core.logger import (
    ChangeLogger
)

from core.permissions import (
    get_user_role
)

from keyboards.main_menu import (
    get_main_menu
)

from aiogram.fsm.context import FSMContext

from core.json_manager import JsonManager

from keyboards.domain_menu import (
    get_domain_menu
)

from states.price_states import (
    PriceStates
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
    lambda msg: msg.text == "🌍 دامنه"
)
async def show_domains(
    message: Message
):
    """
    نمایش لیست دامنه‌های قابل مدیریت.

    اطلاعات از فایل domain_prices.json
    خوانده شده و در قالب Keyboard نمایش داده می‌شود.
    """

    plans = json_manager.get_items(
        "domain_prices.json"
    )

    await message.answer(
        "دامنه مورد نظر را انتخاب کنید:",
        reply_markup=get_domain_menu(
            plans
        )
    )


@router.message(
    lambda msg: msg.text.startswith(".")
)
async def select_domain(
    message: Message,
    state: FSMContext
):
    """
    انتخاب دامنه برای تغییر قیمت.

    بعد از انتخاب:
    - دامنه بررسی می‌شود.
    - شناسه آن ذخیره می‌شود.
    - State دریافت قیمت فعال می‌شود.
    """

    domain = message.text

    plans = json_manager.get_items(
        "domain_prices.json"
    )

    selected = None

    for item in plans:

        if item["title"] == domain:

            selected = item
            break

    if not selected:

        await message.answer(
            "پلن پیدا نشد."
        )
        return

    await state.update_data(
        file_name="domain_prices.json",
        item_id=selected["id"]
    )

    await state.set_state(
        PriceStates.waiting_new_price
    )

    await message.answer(
        f"قیمت فعلی {domain}\n\n"
        f"{selected['price']}\n\n"
        f"قیمت جدید را ارسال کنید:"
    )


@router.message(
    PriceStates.waiting_new_price
)
async def save_new_price(
    message: Message,
    state: FSMContext
):
    """
    ذخیره قیمت جدید دامنه.

    مراحل:
    1. اعتبارسنجی قیمت.
    2. ایجاد Backup.
    3. بروزرسانی JSON.
    4. ثبت Log تغییر.
    5. نمایش نتیجه به مدیر.
    """

    new_price = (
        message.text
        .replace(",", "")
        .strip()
    )

    if not new_price.isdigit():

        await message.answer(
            "❌ قیمت باید عدد باشد."
        )
        return

    data = await state.get_data()

    file_name = data["file_name"]
    item_id = data["item_id"]

    backup_path = (
        backup_manager.create_backup(
            file_name
        )
    )

    result = json_manager.update_price(
        file_name,
        item_id,
        new_price
    )

    await state.clear()

    if not result:

        await message.answer(
            "❌ خطا در ذخیره قیمت"
        )
        return

    change_logger.log_change(
        admin_id=message.from_user.id,
        admin_name=(
            message.from_user.full_name
        ),
        file_name=file_name,
        plan_id=item_id,
        old_price=result[
            "old_price"
        ],
        new_price=result[
            "new_price"
        ]
    )

    role = get_user_role(
        message.from_user.id
    )

    await message.answer(
        f"✅ قیمت بروزرسانی شد\n\n"
        f"قدیم: {result['old_price']}\n"
        f"جدید: {result['new_price']}\n\n"
        f"📦 Backup ایجاد شد\n"
        f"📝 Log ثبت شد",
        reply_markup=get_main_menu(
            role
        )
    )