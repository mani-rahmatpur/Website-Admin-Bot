"""
Authentication Module

این ماژول مسئول مدیریت عملیات احراز هویت است.

وظایف:
- بررسی اطلاعات ورود
- مدیریت نشست کاربران
- کنترل دسترسی بخش‌های مدیریتی
"""
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime, timedelta
import json
import os

load_dotenv()


class AuthManager:
    """
        مدیریت سیستم احراز هویت ربات.

        مسئولیت‌ها:
        - اعتبارسنجی کاربران
        - کنترل نشست‌ها
        - مدیریت وضعیت ورود
        """

    def __init__(
        self,
        security_file="data/security.json"
    ):
        """
            ایجاد نمونه مدیریت احراز هویت.

            در صورت نبود فایل امنیتی،
            فایل پیش‌فرض تنظیمات امنیتی ساخته می‌شود.

            Args:
                security_file (str):
                    مسیر فایل ذخیره تنظیمات امنیتی.
            """

        self.security_file = Path(
            security_file
        )

        self.security_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if not self.security_file.exists():

            self.create_default_security()

    def create_default_security(self):
        """
            ایجاد تنظیمات امنیتی اولیه.

            مقادیر پیش‌فرض:
            - حداکثر تلاش ناموفق ورود
            - مدت زمان قفل شدن حساب
            - لیست کاربران دارای تلاش ناموفق
            """

        data = {
            "max_attempts": 5,
            "lock_minutes": 15,
            "failed_attempts": {}
        }

        self.save(data)

    def load(self):
        """
           بارگذاری اطلاعات امنیتی از فایل JSON.

           Returns:
               dict:
                   اطلاعات تنظیمات امنیتی.
           """

        with open(
            self.security_file,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)

    def save(self, data):
        """
            ذخیره اطلاعات امنیتی در فایل JSON.

            Args:
                data (dict):
                    اطلاعات امنیتی جدید.
            """

        with open(
            self.security_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=2
            )

    def verify_password(
        self,
        telegram_id,
        password
    ):
        """
            بررسی صحت رمز عبور مدیر.

            ابتدا بررسی می‌کند کاربر قفل نشده باشد،
            سپس رمز وارد شده را با رمز اصلی مقایسه می‌کند.

            Args:
                telegram_id (int):
                    شناسه تلگرام کاربر.

                password (str):
                    رمز وارد شده.

            Returns:
                tuple:
                    شامل وضعیت عملیات و نتیجه:
                    - (True, "SUCCESS")
                    - (False, "LOCKED")
                    - (False, "INVALID")
            """

        if self.is_locked(
            telegram_id
        ):
            return False, "LOCKED"

        admin_password = os.getenv(
            "ADMIN_PASSWORD"
        )

        if password == admin_password:

            data = self.load()

            user_id = str(
                telegram_id
            )

            if (
                user_id
                in data["failed_attempts"]
            ):
                del data[
                    "failed_attempts"
                ][user_id]

                self.save(data)

            return True, "SUCCESS"

        self.register_failed_attempt(
            telegram_id
        )

        return False, "INVALID"

    def register_failed_attempt(
        self,
        telegram_id
    ):
        """
            ثبت یک تلاش ناموفق ورود.

            در صورت رسیدن تعداد تلاش‌ها به حد مجاز،
            کاربر برای مدت مشخص قفل می‌شود.

            Args:
                telegram_id (int):
                    شناسه تلگرام کاربر.
            """

        data = self.load()

        user_id = str(
            telegram_id
        )

        if (
            user_id
            not in data[
                "failed_attempts"
            ]
        ):

            data[
                "failed_attempts"
            ][user_id] = {
                "count": 0,
                "locked_until": None
            }

        data[
            "failed_attempts"
        ][user_id]["count"] += 1

        if (
            data[
                "failed_attempts"
            ][user_id]["count"]
            >= data["max_attempts"]
        ):

            lock_time = (
                datetime.now()
                + timedelta(
                    minutes=data[
                        "lock_minutes"
                    ]
                )
            )

            data[
                "failed_attempts"
            ][user_id][
                "locked_until"
            ] = lock_time.isoformat()

        self.save(data)

    def is_locked(
        self,
        telegram_id
    ):
        """
           بررسی وضعیت قفل بودن کاربر.

           Args:
               telegram_id (int):
                   شناسه تلگرام کاربر.

           Returns:
               bool:
                   True اگر کاربر قفل باشد،
                   False در غیر این صورت.
           """

        data = self.load()

        user_id = str(
            telegram_id
        )

        if (
            user_id
            not in data[
                "failed_attempts"
            ]
        ):
            return False

        locked_until = (
            data[
                "failed_attempts"
            ][user_id].get(
                "locked_until"
            )
        )

        if not locked_until:
            return False

        lock_time = datetime.fromisoformat(
            locked_until
        )

        if datetime.now() < lock_time:
            return True

        data[
            "failed_attempts"
        ][user_id] = {
            "count": 0,
            "locked_until": None
        }

        self.save(data)

        return False