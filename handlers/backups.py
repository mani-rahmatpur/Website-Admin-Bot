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
from keyboards.main_menu import (
    get_main_menu
)
from core.backup_manager import (
    BackupManager
)


router = Router()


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
    lambda msg: msg.text == "🔙 بازگشت"
)
async def back_main_menu(
    message: Message
):

    await message.answer(
        "منوی اصلی:",
        reply_markup=get_main_menu()
    )

@router.message(
    lambda msg: msg.text == "📋 مشاهده بکاپ‌ها"
)
async def show_backups(
    message: Message,
    state: FSMContext
):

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

    await message.answer(
        "مدیریت بکاپ‌ها:",
        reply_markup=get_backup_menu()
    )