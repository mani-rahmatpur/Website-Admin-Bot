"""
=========================================================
Admin Manager
=========================================================

مدیریت کامل ادمین‌های ربات

قابلیت‌ها
---------
✔ نمایش لیست ادمین‌ها
✔ افزودن ادمین
✔ حذف ادمین
✔ تغییر نقش ادمین
✔ جلوگیری از حذف آخرین Super Admin
✔ جلوگیری از حذف خود
✔ مدیریت State ها

Author:
Website Admin Bot

Version:
2.0
"""

# =========================================================
# Imports
# =========================================================

from aiogram import Router

from aiogram.types import (
    Message
)

from aiogram.fsm.context import (
    FSMContext
)

from core.json_manager import (
    JsonManager
)

from core.permissions import get_user_role

from keyboards.main_menu import get_main_menu

from core.permissions import (
    is_super_admin
)

from keyboards.admin_menu import (
    get_admin_menu
)

from states.admin_states import (
    AdminStates
)

# =========================================================
# Router
# =========================================================

router = Router()
print("ADMIN ROUTER LOADED")

# =========================================================
# Json Manager
# =========================================================

json_manager = JsonManager(
    "assets/json"
)

# =========================================================
# Helper Functions
# =========================================================


def load_admins() -> list:
    """
    دریافت لیست ادمین‌ها.

    Returns
    -------
    list
        لیست ادمین‌ها.
    """

    data = json_manager.load_json(
        "admins.json"
    )

    if not data:

        return []

    return data.get(
        "admins",
        []
    )


def save_admins(
    admins: list
) -> None:
    """
    ذخیره لیست ادمین‌ها.

    Parameters
    ----------
    admins : list
        لیست جدید ادمین‌ها.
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
    جستجوی ادمین با شناسه.

    Parameters
    ----------
    admin_id : int

    Returns
    -------
    dict | None
    """

    admins = load_admins()

    for admin in admins:

        if admin["id"] == admin_id:

            return admin

    return None


def super_admin_count() -> int:
    """
    تعداد Super Admin ها را برمی‌گرداند.
    """

    admins = load_admins()

    return len(

        [

            admin

            for admin in admins

            if admin["role"] == "super_admin"

        ]

    )

# =========================================================
# Add Admin
# =========================================================


@router.message(
    lambda message: message.text == "➕ افزودن ادمین"
)
async def add_admin_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند افزودن ادمین.

    مراحل:
        1- بررسی سطح دسترسی.
        2- پاک کردن State قبلی.
        3- درخواست شناسه ادمین.
    """

    # --------------------------------------------------
    # بررسی دسترسی
    # --------------------------------------------------

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه افزودن ادمین را دارد."
        )

        return

    # --------------------------------------------------
    # شروع فرآیند
    # --------------------------------------------------

    await state.clear()

    await state.set_state(
        AdminStates.waiting_admin_id
    )

    await message.answer(
        "🆔 شناسه عددی ادمین جدید را وارد کنید."
    )


# =========================================================
# دریافت شناسه
# =========================================================


@router.message(
    AdminStates.waiting_admin_id
)
async def add_admin_get_id(
    message: Message,
    state: FSMContext
):
    """
    دریافت شناسه ادمین.
    """

    admin_id = message.text.strip()

    # --------------------------------------------------
    # اعتبارسنجی
    # --------------------------------------------------

    if not admin_id.isdigit():

        await message.answer(
            "❌ فقط شناسه عددی وارد کنید."
        )

        return

    admin_id = int(
        admin_id
    )

    # --------------------------------------------------
    # جلوگیری از شناسه تکراری
    # --------------------------------------------------

    if get_admin_by_id(
        admin_id
    ):

        await message.answer(
            "❌ این شناسه قبلاً ثبت شده است."
        )

        return

    # --------------------------------------------------
    # ذخیره در FSM
    # --------------------------------------------------

    await state.update_data(
        admin_id=admin_id
    )

    await state.set_state(
        AdminStates.waiting_admin_name
    )

    await message.answer(
        "👤 نام ادمین را وارد کنید."
    )


# =========================================================
# دریافت نام
# =========================================================


@router.message(
    AdminStates.waiting_admin_name
)
async def add_admin_get_name(
    message: Message,
    state: FSMContext
):
    """
    دریافت نام ادمین.
    """

    name = message.text.strip()

    if len(name) < 2:

        await message.answer(
            "❌ نام معتبر وارد کنید."
        )

        return

    await state.update_data(
        admin_name=name
    )

    await state.set_state(
        AdminStates.waiting_admin_role
    )

    await message.answer(
        "🔑 نقش ادمین را وارد کنید.\n\n"
        "admin\n"
        "یا\n"
        "super_admin"
    )


# =========================================================
# دریافت نقش
# =========================================================


@router.message(
    AdminStates.waiting_admin_role
)
async def add_admin_get_role(
    message: Message,
    state: FSMContext
):
    """
    مرحله نهایی افزودن ادمین.
    """

    role = (
        message.text
        .strip()
        .lower()
    )

    # --------------------------------------------------
    # اعتبارسنجی نقش
    # --------------------------------------------------

    if role not in [

        "admin",
        "super_admin"

    ]:

        await message.answer(
            "❌ نقش نامعتبر است."
        )

        return

    # --------------------------------------------------
    # دریافت اطلاعات FSM
    # --------------------------------------------------

    data = await state.get_data()

    admins = load_admins()

    admins.append(

        {

            "id": data[
                "admin_id"
            ],

            "name": data[
                "admin_name"
            ],

            "role": role

        }

    )

    # --------------------------------------------------
    # ذخیره
    # --------------------------------------------------

    save_admins(
        admins
    )

    await state.clear()

    # --------------------------------------------------
    # پیام موفقیت
    # --------------------------------------------------

    await message.answer(
        "✅ ادمین جدید با موفقیت ثبت شد.\n\n"
        f"👤 نام: {data['admin_name']}\n"
        f"🆔 شناسه: {data['admin_id']}\n"
        f"🔑 نقش: {role}",
        reply_markup=get_admin_menu()
    )

# =========================================================
# Remove Admin
# =========================================================


@router.message(
    lambda message: message.text == "➖ حذف ادمین"
)
async def remove_admin_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند حذف ادمین.

    فقط Super Admin مجاز است.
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

        return

    # --------------------------------------------------
    # شروع فرآیند
    # --------------------------------------------------

    await state.clear()

    await state.set_state(
        AdminStates.waiting_remove_admin
    )

    await message.answer(
        "🆔 شناسه ادمین مورد نظر را وارد کنید."
    )


# =========================================================
# دریافت شناسه و حذف ادمین
# =========================================================


@router.message(
    AdminStates.waiting_remove_admin
)
async def remove_admin(
    message: Message,
    state: FSMContext
):
    """
    حذف ادمین.

    بررسی می‌شود:

    - شناسه معتبر باشد.
    - ادمین وجود داشته باشد.
    - کاربر خودش را حذف نکند.
    - آخرین Super Admin حذف نشود.
    """

    # --------------------------------------------------
    # اعتبارسنجی شناسه
    # --------------------------------------------------

    admin_id = message.text.strip()

    if not admin_id.isdigit():

        await message.answer(
            "❌ شناسه باید عدد باشد."
        )

        return

    admin_id = int(
        admin_id
    )

    # --------------------------------------------------
    # جلوگیری از حذف خود
    # --------------------------------------------------

    if admin_id == message.from_user.id:

        await message.answer(
            "❌ نمی‌توانید خودتان را حذف کنید."
        )

        return

    # --------------------------------------------------
    # پیدا کردن ادمین
    # --------------------------------------------------

    target = get_admin_by_id(
        admin_id
    )

    if target is None:

        await message.answer(
            "❌ ادمینی پیدا نشد."
        )

        return

    # --------------------------------------------------
    # جلوگیری از حذف آخرین Super Admin
    # --------------------------------------------------

    if (

        target["role"] == "super_admin"

        and

        super_admin_count() <= 1

    ):

        await message.answer(
            "❌ آخرین Super Admin قابل حذف نیست."
        )

        return

    # --------------------------------------------------
    # حذف از لیست
    # --------------------------------------------------

    admins = load_admins()

    admins.remove(
        target
    )

    save_admins(
        admins
    )

    await state.clear()

    # --------------------------------------------------
    # پیام موفقیت
    # --------------------------------------------------

    await message.answer(

        "✅ ادمین حذف شد.\n\n"

        f"👤 {target['name']}\n"

        f"🆔 {target['id']}\n"

        f"🔑 {target['role']}",

        reply_markup=get_admin_menu()

    )

# =========================================================
# Change Admin Role
# =========================================================


@router.message(
    lambda message: message.text == "🔄 تغییر نقش ادمین"
)
async def change_role_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند تغییر نقش ادمین.

    فقط Super Admin مجاز به تغییر نقش سایر ادمین‌ها است.
    """

    # --------------------------------------------------
    # بررسی سطح دسترسی
    # --------------------------------------------------

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه تغییر نقش ادمین را دارد."
        )

        return

    # --------------------------------------------------
    # شروع فرآیند
    # --------------------------------------------------

    await state.clear()

    await state.set_state(
        AdminStates.waiting_change_role_admin
    )

    await message.answer(
        "🆔 شناسه ادمین را وارد کنید."
    )


# =========================================================
# دریافت شناسه ادمین
# =========================================================


@router.message(
    AdminStates.waiting_change_role_admin
)
async def change_role_get_admin(
    message: Message,
    state: FSMContext
):
    """
    دریافت شناسه ادمین برای تغییر نقش.
    """

    admin_id = message.text.strip()

    # --------------------------------------------------
    # اعتبارسنجی
    # --------------------------------------------------

    if not admin_id.isdigit():

        await message.answer(
            "❌ شناسه باید عدد باشد."
        )

        return

    admin_id = int(
        admin_id
    )

    admin = get_admin_by_id(
        admin_id
    )

    if admin is None:

        await message.answer(
            "❌ ادمینی با این شناسه پیدا نشد."
        )

        return

    # --------------------------------------------------
    # جلوگیری از تغییر نقش خود
    # --------------------------------------------------

    if admin_id == message.from_user.id:

        await message.answer(
            "❌ نمی‌توانید نقش خودتان را تغییر دهید."
        )

        return

    # --------------------------------------------------
    # ذخیره شناسه در FSM
    # --------------------------------------------------

    await state.update_data(
        admin_id=admin_id
    )

    # --------------------------------------------------
    # رفتن به مرحله بعد
    # --------------------------------------------------

    await state.set_state(
        AdminStates.waiting_new_role
    )

    await message.answer(
        "🔑 نقش جدید را وارد کنید.\n\n"
        "admin\n"
        "یا\n"
        "super_admin"
    )

# =========================================================
# دریافت نقش جدید
# =========================================================


@router.message(
    AdminStates.waiting_new_role
)
async def change_role_finish(
    message: Message,
    state: FSMContext
):
    """
    اعمال نقش جدید برای ادمین.
    """

    role = (
        message.text
        .strip()
        .lower()
    )

    # --------------------------------------------------
    # اعتبارسنجی نقش
    # --------------------------------------------------

    if role not in [

        "admin",
        "super_admin"

    ]:

        await message.answer(
            "❌ نقش نامعتبر است."
        )

        return

    # --------------------------------------------------
    # دریافت اطلاعات FSM
    # --------------------------------------------------

    data = await state.get_data()

    admin = get_admin_by_id(
        data["admin_id"]
    )

    if admin is None:

        await message.answer(
            "❌ ادمین پیدا نشد."
        )

        await state.clear()

        return

    # --------------------------------------------------
    # جلوگیری از تغییر نقش آخرین Super Admin
    # --------------------------------------------------

    if (

        admin["role"] == "super_admin"

        and

        role == "admin"

        and

        super_admin_count() <= 1

    ):

        await message.answer(
            "❌ آخرین Super Admin را نمی‌توان به Admin تبدیل کرد."
        )

        return

    # --------------------------------------------------
    # بروزرسانی نقش
    # --------------------------------------------------

    admins = load_admins()

    for item in admins:

        if item["id"] == data["admin_id"]:
            item["role"] = role

            break

    save_admins(
        admins
    )

    await state.clear()

    # --------------------------------------------------
    # پیام موفقیت
    # --------------------------------------------------

    await message.answer(
        "✅ نقش ادمین با موفقیت تغییر کرد.\n\n"
        f"👤 {admin['name']}\n"
        f"🆔 {admin['id']}\n"
        f"🔑 نقش جدید: {role}",
        reply_markup=get_admin_menu()
    )

# =========================================================
# List Admins
# =========================================================


@router.message(
    lambda message: message.text == "📋 لیست ادمین‌ها"
)
async def show_admins(
    message: Message
):
    """
    نمایش لیست کامل ادمین‌های سیستم.

    اطلاعات نمایش داده شده:

    - نام
    - شناسه
    - نقش
    """

    # --------------------------------------------------
    # بررسی سطح دسترسی
    # --------------------------------------------------

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه مشاهده لیست ادمین‌ها را دارد."
        )

        return

    # --------------------------------------------------
    # بارگذاری اطلاعات
    # --------------------------------------------------

    admins = load_admins()

    if not admins:

        await message.answer(
            "❌ هیچ ادمینی ثبت نشده است."
        )

        return

    # --------------------------------------------------
    # ساخت متن خروجی
    # --------------------------------------------------

    text = "👥 لیست ادمین‌ها\n\n"

    for index, admin in enumerate(
        admins,
        start=1
    ):

        text += (

            f"{index}) "

            f"{admin['name']}\n"

            f"🆔 {admin['id']}\n"

            f"🔑 {admin['role']}\n\n"

        )

    # --------------------------------------------------
    # ارسال پیام
    # --------------------------------------------------

    await message.answer(
        text,
        reply_markup=get_admin_menu()
    )


# =========================================================
# Cancel Operation
# =========================================================


@router.message(
    lambda message: message.text == "❌ لغو عملیات"
)
async def cancel_operation(
    message: Message,
    state: FSMContext
):
    """
    لغو عملیات جاری و پاک کردن State.
    """

    await state.clear()

    await message.answer(
        "✅ عملیات لغو شد.",
        reply_markup=get_admin_menu()
    )


# =========================================================
# Back
# =========================================================


from core.permissions import get_user_role
from keyboards.main_menu import get_main_menu


@router.message(
    lambda msg: msg.text == "🔙 بازگشت به منوی اصلی"
)
async def back_main_menu(
    message: Message,
    state: FSMContext
):
    """
    بازگشت به منوی اصلی.
    """

    await state.clear()

    role = get_user_role(
        message.from_user.id
    )

    await message.answer(
        "🏠 به منوی اصلی بازگشتید.",
        reply_markup=get_main_menu(role)
    )
# =========================================================
# Admin Menu
# =========================================================

@router.message(
    lambda message: message.text == "👥 مدیریت ادمین‌ها"
)
async def admin_menu(
    message: Message
):
    """
    نمایش منوی مدیریت ادمین‌ها.
    """

    if not is_super_admin(
        message.from_user.id
    ):

        await message.answer(
            "⛔ فقط Super Admin اجازه دسترسی دارد."
        )

        return

    await message.answer(
        "👥 مدیریت ادمین‌ها",
        reply_markup=get_admin_menu()
    )
