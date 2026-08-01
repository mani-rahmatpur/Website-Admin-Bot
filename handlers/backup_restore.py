"""
Backup Restore Handler

این ماژول مسئول مدیریت بازگردانی Backup است.

وظایف:
- دریافت انتخاب Backup توسط مدیر
- نمایش تایید بازگردانی
- اجرای Restore
- مدیریت لغو عملیات Restore

منطق اصلی Backup در BackupManager قرار دارد.
"""
from pathlib import Path
from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext


from states.backup_states import (
    BackupStates
)


from keyboards.confirm_keyboard import (
    get_confirm_keyboard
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
    lambda msg: msg.text.endswith(".json")
)
async def select_backup(
    message: Message,
    state: FSMContext
):
    """
    انتخاب یک فایل Backup برای بازگردانی.

    مراحل:
    - بررسی فایل انتخاب شده
    - ذخیره مسیر Backup در FSM
    - انتقال کاربر به مرحله تایید Restore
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
        f"⚠️ آیا مطمئن هستید؟\n\n"
        f"فایل:\n"
        f"{selected['name']}\n\n"
        f"بازگردانی انجام شود؟",
        reply_markup=get_confirm_keyboard()
    )



@router.message(
    BackupStates.waiting_restore_confirm
)
async def confirm_restore(
    message: Message,
    state: FSMContext
):
    """
    تایید یا لغو عملیات Restore.

    در صورت تایید:
    - فایل Backup بازگردانی می‌شود.
    - State پاک می‌شود.

    در صورت لغو:
    - عملیات متوقف می‌شود.
    """

    if message.text == "❌ لغو":

        await state.clear()

        await message.answer(
            "❌ عملیات لغو شد"
        )

        return



    if message.text != "✅ تایید بازگردانی":

        return



    data = await state.get_data()


    backup_path = data[
        "backup_path"
    ]


    backup_file = Path(
        backup_path
    )


    target_file = (
        backup_file
        .name
        .split(
            "_",
            1
        )[1]
    )


    result = backup_manager.restore_backup(
        backup_path,
        target_file
    )


    if result:

        await message.answer(
            "✅ بکاپ با موفقیت بازگردانی شد"
        )

    else:

        await message.answer(
            "❌ خطا در بازگردانی بکاپ"
        )


    await state.clear()