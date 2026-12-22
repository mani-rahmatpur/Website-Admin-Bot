"""
Backup Handler Module

این ماژول مسئول مدیریت عملیات مربوط به Backup است.

قابلیت‌ها:
- ساخت بکاپ کامل
- نمایش لیست بکاپ‌ها
- انتخاب بکاپ برای Restore
- تایید یا لغو بازگردانی
- نمایش منوی مدیریت بکاپ

این فایل فقط رابط تلگرام را مدیریت می‌کند
و منطق اصلی Backup در BackupManager قرار دارد.
"""
from aiogram import Router
from aiogram.types import Message, FSInputFile
from keyboards.restore_keyboard import (
    get_restore_keyboard
)
from states.backup_states import (
    BackupStates
)
from keyboards.confirm_keyboard import (
    get_confirm_keyboard
)
from aiogram.fsm.context import FSMContext
from keyboards.backup_menu import (
    get_backup_menu
)

from core.backup_manager import (
    BackupManager
)

router = Router()
"""
Router مربوط به مدیریت Backup.

تمام پیام‌های مرتبط با:
- ساخت Backup
- مشاهده Backupها
- Restore

در این Router مدیریت می‌شوند.
"""

# مدیریت عملیات اصلی Backup و Restore
backup_manager = BackupManager(
    "assets/json",
    "backups"
)


@router.message(
    lambda message: message.text and message.text.endswith(".zip")
)
async def select_backup(
    message: Message,
    state: FSMContext
):
    """
    انتخاب یک فایل Backup برای بازگردانی.

    کاربر یک فایل ZIP انتخاب می‌کند.
    مسیر فایل ذخیره شده و وارد مرحله
    تایید Restore می‌شود.

    Args:
        message (Message):
            پیام انتخاب فایل.

        state (FSMContext):
            مدیریت وضعیت Restore.
    """

    data = await state.get_data()

    backups = data.get(
        "backups",
        []
    )

    selected = None

    for backup in backups:

        if backup["name"] == message.text:

            selected = backup
            break


    if not selected:

        await message.answer(
            "❌ بکاپ پیدا نشد"
        )

        return


    await state.update_data(
        backup_path=selected["path"]
    )


    await state.set_state(
        BackupStates.waiting_restore_confirm
    )


    await message.answer(
        f"⚠️ تایید بازگردانی\n\n"
        f"فایل:\n"
        f"{selected['name']}\n\n"
        f"آیا مطمئن هستید؟",
        reply_markup=get_confirm_keyboard()
    )


@router.message(
    lambda msg: msg.text == "📦 ساخت بکاپ کامل"
)
async def create_full_backup(
    message: Message
):
    """
    ساخت Backup کامل از اطلاعات سیستم.

    پس از ایجاد فایل ZIP،
    آن را برای مدیر ارسال می‌کند.

    Args:
        message (Message):
            پیام درخواست ساخت Backup.
    """

    zip_path = (
        backup_manager
        .create_full_zip_backup()
    )

    if not zip_path:

        await message.answer(
            "❌ خطا در ساخت بکاپ"
        )

        return


    file = FSInputFile(
        zip_path
    )


    await message.answer_document(
        file,
        caption=
        "✅ بکاپ کامل ساخته شد"
    )

@router.message(
    lambda msg: msg.text == "📋 مشاهده بکاپ‌ها"
)
async def show_backups(
    message: Message,
    state: FSMContext
):
    """
    نمایش لیست Backupهای موجود.

    اطلاعات نمایش داده شده:
    - نام فایل
    - حجم
    - زمان ایجاد

    حداکثر ۱۰ Backup آخر نمایش داده می‌شود.
    """

    backups = (
        backup_manager
        .get_backups()
    )

    if not backups:

        await message.answer(
            "❌ هیچ بکاپی وجود ندارد."
        )

        return


    text = "📋 لیست بکاپ‌ها:\n\n"


    for index, backup in enumerate(
        backups[:10],
        start=1
    ):

        size_kb = round(
            backup["size"] / 1024,
            2
        )

        created = (
            backup["created"]
            .strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )


        text += (
            f"{index}️⃣ {backup['name']}\n"
            f"📦 حجم: {size_kb} KB\n"
            f"🕒 زمان: {created}\n\n"
        )


    await message.answer(
        text
    )

@router.message(
    lambda msg: msg.text == "♻️ بازگردانی بکاپ"
)
async def restore_menu(
    message: Message,
    state: FSMContext
):
    """
    نمایش لیست Backupهای موجود.

    اطلاعات نمایش داده شده:
    - نام فایل
    - حجم
    - زمان ایجاد

    حداکثر ۱۰ Backup آخر نمایش داده می‌شود.
    """

    backups = (
        backup_manager
        .get_backups()
    )


    if not backups:

        await message.answer(
            "❌ بکاپی وجود ندارد."
        )

        return


    await state.update_data(
        backups=backups
    )


    await message.answer(
        "یک بکاپ را انتخاب کنید:",
        reply_markup=get_restore_keyboard(
            backups
        )
    )

@router.message(
    BackupStates.waiting_restore_confirm
)
async def confirm_restore(
    message: Message,
    state: FSMContext
):
    """
    تایید نهایی عملیات Restore.

    مراحل:
    1. بررسی تایید مدیر.
    2. ایجاد Backup ایمنی قبل از Restore.
    3. بازگردانی فایل ZIP.
    4. پاک کردن State.

    در صورت لغو، عملیات متوقف می‌شود.
    """

    if message.text == "❌ لغو":

        await state.clear()

        await message.answer(
            "❌ عملیات لغو شد",
            reply_markup=get_backup_menu()
        )

        return


    if message.text != "✅ تایید بازگردانی":

        return


    data = await state.get_data()

    safety_backup = (
        backup_manager
        .create_restore_backup()
    )

    backup_path = data.get(
        "backup_path"
    )

    result = backup_manager.restore_zip_backup(
        backup_path
    )


    if result:

        await message.answer(
            "✅ بکاپ با موفقیت بازگردانی شد",
            reply_markup=get_backup_menu()
        )

    else:

        await message.answer(
            "❌ خطا در بازگردانی"
        )


    await state.clear()

@router.message(
    lambda msg: msg.text == "📁 بکاپ‌ها"
)
async def backup_menu(
    message: Message
):
    """
    نمایش منوی مدیریت Backup.

    این تابع زمانی اجرا می‌شود
    که مدیر وارد بخش Backup شود.
    """

    await message.answer(
        "مدیریت بکاپ‌ها:",
        reply_markup=get_backup_menu()
    )