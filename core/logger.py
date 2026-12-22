"""
Change Logger Module

این ماژول مسئول ثبت تغییرات مربوط به
مدیریت قیمت‌ها و اطلاعات پلن‌ها است.

قابلیت‌ها:
- ثبت تغییرات انجام شده توسط مدیر
- ذخیره لاگ در Excel
- ذخیره لاگ در JSON

اطلاعات ثبت شده:
- تاریخ و زمان تغییر
- شناسه مدیر
- نام مدیر
- فایل تغییر یافته
- شناسه پلن
- قیمت قبلی
- قیمت جدید
"""
from pathlib import Path
from datetime import datetime
import json

from openpyxl import Workbook
from openpyxl import load_workbook


class ChangeLogger:
    """
        مدیریت ثبت تغییرات سیستم.

        این کلاس برای ثبت تغییرات بخش‌هایی مانند
        قیمت پلن‌ها استفاده می‌شود.

        خروجی لاگ:
        - فایل Excel برای گزارش‌گیری
        - فایل JSON برای استفاده داخلی برنامه
        """

    def __init__(
        self,
        excel_file="logs/changes.xlsx",
        json_file="logs/changes.json"
    ):
        """
            مقداردهی اولیه سیستم ثبت تغییرات.

            در صورت نبود مسیرهای ذخیره‌سازی،
            پوشه‌های مورد نیاز ایجاد می‌شوند.

            Args:
                excel_file (str):
                    مسیر فایل Excel لاگ‌ها.

                json_file (str):
                    مسیر فایل JSON لاگ‌ها.
            """

        self.excel_file = Path(
            excel_file
        )

        self.json_file = Path(
            json_file
        )

        self.excel_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.json_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self._init_excel()
        self._init_json()

    def _init_excel(self):
        """
            ایجاد فایل Excel اولیه.

            اگر فایل Excel وجود نداشته باشد،
            یک فایل جدید همراه با Headerهای ثبت تغییرات
            ساخته می‌شود.
            """

        if self.excel_file.exists():
            return

        wb = Workbook()

        ws = wb.active

        ws.append([
            "Date",
            "Time",
            "Admin ID",
            "Admin Name",
            "File",
            "Plan ID",
            "Old Price",
            "New Price"
        ])

        wb.save(
            self.excel_file
        )

    def _init_json(self):
        """
            ایجاد فایل JSON اولیه.

            در صورت نبود فایل،
            یک آرایه خالی JSON ایجاد می‌شود.
            """

        if self.json_file.exists():
            return

        with open(
            self.json_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                [],
                f,
                ensure_ascii=False,
                indent=2
            )

    def log_change(
        self,
        admin_id,
        admin_name,
        file_name,
        plan_id,
        old_price,
        new_price
    ):
        """
            ثبت یک تغییر قیمت.

            اطلاعات تغییر ساخته شده و همزمان
            در فایل Excel و JSON ذخیره می‌شود.

            Args:
                admin_id (int):
                    شناسه مدیر انجام‌دهنده تغییر.

                admin_name (str):
                    نام مدیر.

                file_name (str):
                    نام فایل مربوط به تغییر.

                plan_id (str | int):
                    شناسه پلن.

                old_price:
                    قیمت قبلی.

                new_price:
                    قیمت جدید.

            Returns:
                bool:
                    در صورت موفقیت True برمی‌گرداند.
            """

        now = datetime.now()

        record = {
            "date": now.strftime(
                "%Y-%m-%d"
            ),
            "time": now.strftime(
                "%H:%M:%S"
            ),
            "admin_id": admin_id,
            "admin_name": admin_name,
            "file": file_name,
            "plan_id": plan_id,
            "old_price": old_price,
            "new_price": new_price
        }

        self._write_excel(
            record
        )

        self._write_json(
            record
        )

        return True

    def _write_excel(
        self,
        record
    ):
        """
            ذخیره یک رکورد تغییر در فایل JSON.

            Args:
                record (dict):
                    اطلاعات کامل تغییر.
            """

        wb = load_workbook(
            self.excel_file
        )

        ws = wb.active

        ws.append([
            record["date"],
            record["time"],
            record["admin_id"],
            record["admin_name"],
            record["file"],
            record["plan_id"],
            record["old_price"],
            record["new_price"]
        ])

        wb.save(
            self.excel_file
        )

    def _write_json(
        self,
        record
    ):

        with open(
            self.json_file,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

        data.append(
            record
        )

        with open(
            self.json_file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=2
            )