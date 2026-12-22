"""
Home Manager Handler

این ماژول مسئول مدیریت تنظیمات صفحه اصلی سایت است.

قابلیت‌ها:
- نمایش منوی مدیریت صفحه اصلی
- تغییر عنوان سایت
- تغییر توضیحات سایت
- مدیریت Stateهای مربوط به تغییر اطلاعات
- ارسال نتیجه عملیات به مدیر
"""
from aiogram import Router
from aiogram.types import Message

from keyboards.home_menu import (
    get_home_menu
)

from aiogram.fsm.context import FSMContext

from states.homepage_states import (
    HomePageStates
)

from core.home_manager import (
    HomeManager
)



router = Router()
"""
Router مربوط به مدیریت صفحه اصلی.

تمام عملیات مربوط به:
- عنوان سایت
- توضیحات سایت

در این Router مدیریت می‌شود.
"""

# --------------------------------------------------
# Home Manager
# --------------------------------------------------
# مدیریت منطق تغییر و ذخیره اطلاعات صفحه اصلی
home_manager = HomeManager()
@router.message(
    lambda msg: msg.text == "📊 مدیریت صفحه اصلی"
)
async def homepage_menu(
    message: Message
):
    """
    نمایش منوی مدیریت صفحه اصلی.
    """

    await message.answer(
        "مدیریت صفحه اصلی:",
        reply_markup=get_home_menu()
    )

# =========================================================
# Change Website Title
# =========================================================

@router.message(
    lambda message: message.text == "✏️ تغییر عنوان سایت"
)
async def change_title_start(
    message: Message,
    state: FSMContext
):
    """
شروع فرآیند تغییر عنوان سایت.

مراحل:
- پاک کردن State قبلی
- فعال کردن State دریافت عنوان جدید
- نمایش عنوان فعلی به مدیر
"""

    await state.clear()

    await state.set_state(
        HomePageStates.waiting_new_title
    )

    await message.answer(

        "✏️ عنوان جدید سایت را وارد کنید.\n\n"
        f"عنوان فعلی:\n{home_manager.get_title()}"

    )
# =========================================================
# Save Website Title
# =========================================================

@router.message(
    HomePageStates.waiting_new_title
)
async def save_new_title(
    message: Message,
    state: FSMContext
):
    """
ذخیره عنوان جدید سایت.

مراحل:
- ارسال عنوان جدید به HomeManager
- ثبت تغییر در سیستم
- پاک کردن State
- نمایش نتیجه به مدیر
"""

    success, result = home_manager.update_title(

        admin_id=message.from_user.id,

        admin_name=message.from_user.full_name,

        new_title=message.text.strip()

    )

    # ----------------------------------------------
    # Error
    # ----------------------------------------------

    if not success:

        await message.answer(
            f"❌ {result}"
        )

        return

    # ----------------------------------------------
    # Success
    # ----------------------------------------------

    await state.clear()

    await message.answer(

        "✅ عنوان سایت با موفقیت بروزرسانی شد.\n\n"

        f"عنوان قبلی:\n"

        f"{result['old_title']}\n\n"

        f"عنوان جدید:\n"

        f"{result['new_title']}",

        reply_markup=get_home_menu()

    )

# =========================================================
# Change Website Description
# =========================================================

@router.message(
    lambda message: message.text == "📝 تغییر توضیحات سایت"
)
async def change_description_start(
    message: Message,
    state: FSMContext
):
    """
    شروع فرآیند تغییر توضیحات سایت.
    """

    await state.clear()

    await state.set_state(
        HomePageStates.waiting_new_description
    )

    await message.answer(

        "📝 توضیحات جدید سایت را وارد کنید.\n\n"
        f"توضیحات فعلی:\n{home_manager.get_description()}"

    )

# =========================================================
# Save Website Description
# =========================================================

@router.message(
    HomePageStates.waiting_new_description
)
async def save_new_description(
    message: Message,
    state: FSMContext
):
    """
    ذخیره توضیحات جدید سایت.
    """

    success, result = home_manager.update_description(

        admin_id=message.from_user.id,

        admin_name=message.from_user.full_name,

        new_description=message.text.strip()

    )

    # ----------------------------------------------
    # Error
    # ----------------------------------------------

    if not success:

        await message.answer(
            f"❌ {result}"
        )

        return

    # ----------------------------------------------
    # Success
    # ----------------------------------------------

    await state.clear()

    await message.answer(

        "✅ توضیحات سایت با موفقیت بروزرسانی شد.\n\n"

        "توضیحات جدید:\n\n"

        f"{result['new_description']}",

        reply_markup=get_home_menu()

    )