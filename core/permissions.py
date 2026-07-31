"""
Permission Manager

مدیریت سطح دسترسی ادمین‌های سیستم.
"""

from core.json_manager import JsonManager

# ==========================================================
# Json Manager
# ==========================================================

json_manager = JsonManager(
    "assets/json"
)


# ==========================================================
# Permission Functions
# ==========================================================

def get_user_role(
    user_id: int
) -> str | None:
    """
    دریافت نقش یک کاربر.

    Args:
        user_id (int):
            شناسه تلگرام کاربر.

    Returns:
        str | None:
            نقش کاربر یا None در صورت پیدا نشدن.
    """

    # --------------------------------------------------
    # بارگذاری اطلاعات
    # --------------------------------------------------

    data = json_manager.load_json(
        "admins.json"
    )

    admins = data.get(
        "admins",
        []
    )

    # --------------------------------------------------
    # جستجوی کاربر
    # --------------------------------------------------

    for admin in admins:

        if admin["id"] == user_id:

            return admin["role"]

    return None


def is_super_admin(
    user_id: int
) -> bool:
    """
    بررسی Super Admin بودن کاربر.

    Args:
        user_id (int):
            شناسه تلگرام.

    Returns:
        bool:
            True اگر Super Admin باشد.
    """

    return (
        get_user_role(
            user_id
        ) == "super_admin"
    )


def is_admin(
    user_id: int
) -> bool:
    """
    بررسی اینکه کاربر ادمین است یا خیر.

    Args:
        user_id (int):
            شناسه تلگرام.

    Returns:
        bool:
            True اگر کاربر Admin یا Super Admin باشد.
    """

    return get_user_role(
        user_id
    ) in (
        "admin",
        "super_admin"
    )