"""
==========================================================
Admin Manager
----------------------------------------------------------
مدیریت کامل ادمین‌های ربات

وظایف این فایل:

• نمایش منوی مدیریت ادمین‌ها
• نمایش لیست ادمین‌ها
• افزودن ادمین جدید
• حذف ادمین
• تغییر نقش ادمین
• اعتبارسنجی سطح دسترسی
• جلوگیری از حذف آخرین Super Admin
• مدیریت Stateهای مربوط به ادمین

Author : Mani Rahmatpur
Project : Website Admin Bot
==========================================================
"""
from aiogram import Router
from aiogram.types import Message
from utils.admin_permissions import (
    is_super_admin
)


from core.permissions import (
    is_super_admin
)

from keyboards.admin_menu import (
    get_admin_menu
)

from aiogram.fsm.context import FSMContext

from states.admin_states import (
    AdminStates
)

from keyboards.admin_role_keyboard import (
    get_role_keyboard
)

from keyboards.main_menu import (
    get_main_menu
)

from core.json_manager import (
    JsonManager
)


router = Router()

json_manager = JsonManager(
    "assets/json"
)


@router.message(
    lambda msg: msg.text == "👥 مدیریت ادمین‌ها"
)
async def admin_menu(
    message: Message
):

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "❌ شما دسترسی لازم را ندارید"
        )

        return

@router.message(
    lambda msg: msg.text == "📋 لیست ادمین‌ها"
)
async def show_admins(
    message: Message
):

    data = json_manager.load_json(
        "admins.json"
    )

    admins = data.get(
        "admins",
        []
    )

    if not admins:

        await message.answer(
            "❌ هیچ ادمینی ثبت نشده است"
        )

        return

    text = "👥 لیست ادمین‌ها\n\n"

    for admin in admins:

        text += (
            f"🆔 {admin['id']}\n"
            f"👤 {admin['name']}\n"
            f"🔑 {admin['role']}\n\n"
        )

    await message.answer(
        text
    )


@router.message(
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_main(
    message: Message
):

    await message.answer(
        "منوی اصلی:",
        reply_markup=get_main_menu()
    )

async def add_admin_start(
    message: Message,
    state: FSMContext
):

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه افزودن ادمین دارد."
        )

        return

@router.message(
    AdminStates.waiting_admin_id
)
async def get_admin_id(
    message: Message,
    state: FSMContext
):

    admin_id = message.text.strip()

    if not admin_id.isdigit():

        await message.answer(
            "❌ فقط عدد وارد کنید"
        )

        return

    await state.update_data(
        admin_id=int(admin_id)
    )

    await state.set_state(
        AdminStates.waiting_admin_name
    )

    await message.answer(
        "👤 نام ادمین را وارد کنید:"
    )

@router.message(
    AdminStates.waiting_admin_name
)
async def get_admin_name(
    message: Message,
    state: FSMContext
):

    await state.update_data(
        admin_name=message.text
    )

    await state.set_state(
        AdminStates.waiting_admin_role
    )

    await message.answer(
        "نقش را انتخاب کنید:",
        reply_markup=get_role_keyboard()
    )

@router.message(
    AdminStates.waiting_admin_role
)
async def save_admin(
    message: Message,
    state: FSMContext
):

    role_map = {
        "🔑 Super Admin": "super_admin",
        "👤 Admin": "admin"
    }

    if message.text not in role_map:

        await message.answer(
            "❌ یک نقش معتبر انتخاب کنید"
        )

        return

    data = await state.get_data()

    admin_id = data["admin_id"]

    admin_name = data["admin_name"]

    role = role_map[
        message.text
    ]

    admins_data = json_manager.load_json(
        "admins.json"
    )

    admins = admins_data.get(
        "admins",
        []
    )

    for admin in admins:

        if admin["id"] == admin_id:

            await message.answer(
                "❌ این ادمین قبلاً ثبت شده است"
            )

            return

    admins.append(
        {
            "id": admin_id,
            "name": admin_name,
            "role": role
        }
    )

    admins_data["admins"] = admins

    json_manager.save_json(
        "admins.json",
        admins_data
    )

    await state.clear()

    await message.answer(
        f"✅ ادمین اضافه شد\n\n"
        f"👤 {admin_name}\n"
        f"🆔 {admin_id}\n"
        f"🔑 {role}",
        reply_markup=get_admin_menu()
    )

@router.message(
    lambda msg: msg.text == "➖ حذف ادمین"
)
async def remove_admin_menu(
    message: Message,
    state: FSMContext
):
    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "❌ فقط Super Admin اجازه این کار را دارد"
        )

        await state.clear()

        return

    data = json_manager.load_json(
        "admins.json"
    )

    admins = data.get(
        "admins",
        []
    )

    if not admins:

        await message.answer(
            "❌ هیچ ادمینی وجود ندارد"
        )

        return

    text = "👥 لیست ادمین‌ها:\n\n"

    for admin in admins:

        text += (
            f"🆔 {admin['id']}\n"
            f"👤 {admin['name']}\n"
            f"🔑 {admin['role']}\n\n"
        )

    text += "\n\nآیدی ادمینی که می‌خواهید حذف شود را وارد کنید:"

    await state.set_state(
        AdminStates.waiting_remove_admin
    )

    await message.answer(
        text
    )

@router.message(
    AdminStates.waiting_remove_admin
)
async def remove_admin(
    message: Message,
    state: FSMContext
):

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه حذف ادمین دارد."
        )

        await state.clear()

        return


    admin_id = message.text.strip()

