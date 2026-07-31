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
from core.permissions import (
    is_super_admin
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

# ==========================================================
# Router
# ==========================================================

# Router اختصاصی مدیریت ادمین‌ها
router = Router()
router = Router()


# ==========================================================
# Json Manager
# ==========================================================

# مدیریت فایل‌های JSON پروژه
json_manager = JsonManager(
    "assets/json"
)
json_manager = JsonManager(
    "assets/json"
)

# ==========================================================
# Helper Functions
# ==========================================================

def load_admins() -> list:
    """
    بارگذاری لیست ادمین‌ها از فایل admins.json
    """

    admins = load_admins()

    admins = load_admins()


def save_admins(
    admins: list
) -> None:
    """
    ذخیره لیست ادمین‌ها در فایل admins.json.

    Args:
        admins (list):
            لیست کامل ادمین‌ها که باید در فایل
            admins.json ذخیره شود.
    """

    json_manager.save_json(
        "admins.json",
        {
            "admins": admins
        }
    )


def get_admin_by_id(
    admin_id: int
):
    """
    جستجوی ادمین بر اساس شناسه
    """

    admins = load_admins()

    for admin in admins:

        if admin["id"] == admin_id:

            return admin

    return None


def super_admin_count() -> int:
    """
    تعداد Super Admin های ثبت شده را برمی‌گرداند.

    Returns:
        int: تعداد ادمین‌هایی که نقش آن‌ها
        "super_admin" است.
    """

    return sum(
        1
        for admin in load_admins()
        if admin["role"] == "super_admin"
    )


# ==========================================================
# Message Handlers
# ==========================================================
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
    # --------------------------------------------------
    # نمایش منوی مدیریت ادمین‌ها
    # --------------------------------------------------

    await message.answer(
        "👥 منوی مدیریت ادمین‌ها",
        reply_markup=get_admin_menu()
    )

@router.message(
    lambda msg: msg.text == "📋 لیست ادمین‌ها"
)
async def show_admins(
    message: Message
):
    """
    نمایش لیست تمام ادمین‌های ثبت‌شده.
    """

    # --------------------------------------------------
    # بارگذاری اطلاعات ادمین‌ها
    # --------------------------------------------------

    admins = load_admins()

    # --------------------------------------------------
    # بررسی وجود ادمین
    # --------------------------------------------------

    if not admins:

        await message.answer(
            "❌ هیچ ادمینی ثبت نشده است."
        )

        return

    # --------------------------------------------------
    # تولید متن خروجی
    # --------------------------------------------------

    text = (
        "👥 لیست ادمین‌های سیستم\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
    )

    for index, admin in enumerate(
        admins,
        start=1
    ):

        role = (
            "Super Admin"
            if admin["role"] == "super_admin"
            else "Admin"
        )

        text += (
            f"{index}. 👤 {admin['name']}\n"
            f"🆔 {admin['id']}\n"
            f"🔑 {role}\n\n"
        )

    # --------------------------------------------------
    # ارسال پاسخ
    # --------------------------------------------------

    await message.answer(
        text
    )

@router.message(
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_main(
    message: Message,
    state: FSMContext
):
    """
    بازگشت به منوی اصلی و خروج از هر وضعیت (State) فعال.
    """

    # --------------------------------------------------
    # پاک‌سازی وضعیت فعلی
    # --------------------------------------------------

    await state.clear()

    # --------------------------------------------------
    # نمایش منوی اصلی
    # --------------------------------------------------

    await message.answer(
        "🏠 به منوی اصلی بازگشتید.",
        reply_markup=get_main_menu()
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

def save_admins(
    admins: list[dict]
) -> None:
    """
    ذخیره لیست ادمین‌ها در فایل admins.json.

    Args:
        admins (list[dict]):
            لیست ادمین‌ها شامل شناسه، نام و نقش.
    """

    json_manager.save_json(
        "admins.json",
        {
            "admins": admins
        }
    )

@router.message(
    AdminStates.waiting_remove_admin
)
async def remove_admin(
    message: Message,
    state: FSMContext
):
    """
    حذف ادمین از سیستم.

    این تابع:
    - فقط توسط Super Admin قابل اجرا است.
    - وجود ادمین را بررسی می‌کند.
    - از حذف آخرین Super Admin جلوگیری می‌کند.
    - از حذف خود کاربر جلوگیری می‌کند.
    - اطلاعات جدید را در فایل admins.json ذخیره می‌کند.
    """

    # --------------------------------------------------
    # بررسی سطح دسترسی
    # --------------------------------------------------

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه حذف ادمین را دارد."
        )

        await state.clear()

        return

    # --------------------------------------------------
    # اعتبارسنجی شناسه
    # --------------------------------------------------

    admin_id = message.text.strip()

    if not admin_id.isdigit():

        await message.answer(
            "❌ لطفاً فقط شناسه عددی وارد کنید."
        )

        return

    admin_id = int(admin_id)

    # --------------------------------------------------
    # جلوگیری از حذف خود
    # --------------------------------------------------

    if admin_id == message.from_user.id:

        await message.answer(
            "❌ شما نمی‌توانید حساب کاربری خودتان را حذف کنید."
        )

        return

    # --------------------------------------------------
    # بارگذاری ادمین‌ها
    # --------------------------------------------------

    admins = load_admins()

    target_admin = None

    for admin in admins:

        if admin["id"] == admin_id:

            target_admin = admin

            break

    # --------------------------------------------------
    # بررسی وجود ادمین
    # --------------------------------------------------

    if target_admin is None:

        await message.answer(
            "❌ ادمینی با این شناسه پیدا نشد."
        )

        return

    # --------------------------------------------------
    # جلوگیری از حذف آخرین Super Admin
    # --------------------------------------------------

    if (
        target_admin["role"] == "super_admin"
        and super_admin_count() <= 1
    ):

        await message.answer(
            "❌ آخرین Super Admin قابل حذف نیست."
        )

        return

    # --------------------------------------------------
    # حذف ادمین
    # --------------------------------------------------

    admins.remove(
        target_admin
    )

    save_admins(
        admins
    )

    # --------------------------------------------------
    # پاک کردن State
    # --------------------------------------------------

    await state.clear()

    # --------------------------------------------------
    # پیام موفقیت
    # --------------------------------------------------

    await message.answer(
        f"✅ ادمین با موفقیت حذف شد.\n\n"
        f"👤 نام: {target_admin['name']}\n"
        f"🆔 شناسه: {target_admin['id']}\n"
        f"🔑 نقش: {target_admin['role']}",
        reply_markup=get_admin_menu()
    )

@router.message(
    lambda msg: msg.text == "🔄 تغییر نقش ادمین"
)
async def change_admin_role_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند تغییر نقش ادمین.
    """

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه تغییر نقش ادمین را دارد."
        )

        return

    admins = load_admins()

    if not admins:

        await message.answer(
            "❌ هیچ ادمینی ثبت نشده است."
        )

        return

    text = "👥 لیست ادمین‌ها\n\n"

    for admin in admins:

        text += (
            f"🆔 {admin['id']}\n"
            f"👤 {admin['name']}\n"
            f"🔑 {admin['role']}\n\n"
        )

    text += "\nآیدی ادمین موردنظر را ارسال کنید."

    await state.set_state(
        AdminStates.waiting_change_role_id
    )

    await message.answer(
        text
    )

@router.message(
    AdminStates.waiting_change_role_id
)
async def get_change_role_admin(
    message: Message,
    state: FSMContext
):
    """
    دریافت شناسه ادمین جهت تغییر نقش.
    """

    admin_id = message.text.strip()

    if not admin_id.isdigit():

        await message.answer(
            "❌ فقط شناسه عددی وارد کنید."
        )

        return

    admin_id = int(admin_id)

    admin = get_admin_by_id(
        admin_id
    )

    if admin is None:

        await message.answer(
            "❌ ادمین پیدا نشد."
        )

        return

    if admin["id"] == message.from_user.id:

        await message.answer(
            "❌ امکان تغییر نقش خودتان وجود ندارد."
        )

        return

    await state.update_data(
        admin_id=admin_id
    )

    await state.set_state(
        AdminStates.waiting_change_role
    )

    await message.answer(
        f"نقش فعلی: {admin['role']}\n\n"
        f"نقش جدید را انتخاب کنید.",
        reply_markup=get_role_keyboard()
    )

@router.message(
    AdminStates.waiting_change_role
)
async def save_new_role(
    message: Message,
    state: FSMContext
):
    """
    ذخیره نقش جدید ادمین.
    """

    role_map = {
        "🔑 Super Admin": "super_admin",
        "👤 Admin": "admin"
    }

    if message.text not in role_map:

        await message.answer(
            "❌ نقش معتبر انتخاب کنید."
        )

        return

    data = await state.get_data()

    admin_id = data["admin_id"]

    admins = load_admins()

    target_admin = get_admin_by_id(
        admin_id
    )

    if target_admin is None:

        await message.answer(
            "❌ ادمین پیدا نشد."
        )

        return

    old_role = target_admin["role"]

    new_role = role_map[
        message.text
    ]

    if old_role == "super_admin" \
            and new_role == "admin":

        if super_admin_count() <= 1:

            await message.answer(
                "❌ آخرین Super Admin قابل تغییر نیست."
            )

            return

    target_admin["role"] = new_role

    save_admins(
        admins
    )

    await state.clear()

    await message.answer(
        f"✅ نقش ادمین تغییر کرد.\n\n"
        f"👤 {target_admin['name']}\n"
        f"🆔 {target_admin['id']}\n"
        f"🔑 {old_role} ➜ {new_role}",
        reply_markup=get_admin_menu()
    )

@router.message(
    AdminStates.waiting_remove_admin
)
async def remove_admin(
    message: Message,
    state: FSMContext
):
    """
    حذف ادمین از سیستم

    این تابع:
    - فقط توسط Super Admin قابل اجرا است.
    - وجود ادمین را بررسی می‌کند.
    - از حذف آخرین Super Admin جلوگیری می‌کند.
    - از حذف خود ادمین جلوگیری می‌کند.
    - اطلاعات جدید را در فایل ذخیره می‌کند.
    """

    # --------------------------------------------------
    # بررسی سطح دسترسی
    # --------------------------------------------------
    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه حذف ادمین را دارد."
        )

        await state.clear()

        return

    # --------------------------------------------------
    # اعتبارسنجی شناسه وارد شده
    # --------------------------------------------------
    admin_id = message.text.strip()

    if not admin_id.isdigit():

        await message.answer(
            "❌ لطفاً فقط شناسه عددی وارد کنید."
        )

        return

    admin_id = int(admin_id)

    # --------------------------------------------------
    # جلوگیری از حذف خود
    # --------------------------------------------------
    if admin_id == message.from_user.id:

        await message.answer(
            "❌ شما نمی‌توانید حساب کاربری خودتان را حذف کنید."
        )

        return

    # --------------------------------------------------
    # بارگذاری لیست ادمین‌ها
    # --------------------------------------------------
    admins = load_admins()

    # --------------------------------------------------
    # جستجوی ادمین
    # --------------------------------------------------
    target_admin = get_admin_by_id(
        admin_id
    )

    if target_admin is None:

        await message.answer(
            "❌ ادمینی با این شناسه پیدا نشد."
        )

        return

    # --------------------------------------------------
    # جلوگیری از حذف آخرین Super Admin
    # --------------------------------------------------
    if (
        target_admin["role"] == "super_admin"
        and
        super_admin_count() <= 1
    ):

        await message.answer(
            "❌ آخرین Super Admin قابل حذف نیست."
        )

        return

    # --------------------------------------------------
    # حذف ادمین
    # --------------------------------------------------
    admins.remove(
        target_admin
    )

    save_admins(
        admins
    )

    await state.clear()

    # --------------------------------------------------
    # پیام موفقیت
    # --------------------------------------------------
    await message.answer(
        f"✅ ادمین با موفقیت حذف شد.\n\n"
        f"👤 نام: {target_admin['name']}\n"
        f"🆔 شناسه: {target_admin['id']}\n"
        f"🔑 نقش: {target_admin['role']}",
        reply_markup=get_admin_menu()
    )

@router.message(
    lambda msg: msg.text == "➕ افزودن ادمین"
)
async def add_admin_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند افزودن ادمین جدید.
    """

    # --------------------------------------------------
    # بررسی سطح دسترسی
    # --------------------------------------------------

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه افزودن ادمین را دارد."
        )

        return

    # --------------------------------------------------
    # پاک کردن State قبلی
    # --------------------------------------------------

    await state.clear()

    # --------------------------------------------------
    # تغییر وضعیت
    # --------------------------------------------------

    await state.set_state(
        AdminStates.waiting_admin_id
    )

    # --------------------------------------------------
    # دریافت شناسه ادمین
    # --------------------------------------------------

    await message.answer(
        "🆔 شناسه عددی ادمین جدید را وارد کنید."
    )

@router.message(
    lambda msg: msg.text == "❌ لغو"
)
async def cancel_admin_operation(
    message: Message,
    state: FSMContext
):
    """
    لغو عملیات جاری مدیریت ادمین.
    """

    await state.clear()

    await message.answer(
        "✅ عملیات لغو شد.",
        reply_markup=get_admin_menu()
    )

def get_admin_by_id(
    admin_id: int
) -> dict | None:
    """
    جستجوی یک ادمین بر اساس شناسه.
    """

    admins = load_admins()

    for admin in admins:

        if admin["id"] == admin_id:

            return admin

    return None