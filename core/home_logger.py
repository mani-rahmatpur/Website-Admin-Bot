"""
Home Logger Module

این ماژول مسئول ثبت تغییرات صفحه اصلی سایت است.

قابلیت‌ها:
- ثبت تغییرات انجام شده توسط مدیر
- ذخیره لاگ در فایل Excel
- ذخیره لاگ در فایل JSON

اطلاعات ثبت شده شامل:
- شناسه مدیر
- نام مدیر
- بخش تغییر یافته
- مقدار قبلی
- مقدار جدید
- زمان تغییر
"""
from pathlib import Path
from datetime import datetime
import json

from openpyxl import Workbook
from openpyxl import load_workbook

from core.backup_manager import (
    BackupManager
)

from core.home_logger import (
    HomeLogger
)


class HomeLogger:
    """
    ثبت تغییرات صفحه اصلی.

    اطلاعات در دو فرمت ذخیره می‌شوند:

    - Excel
    - JSON
    """

    def __init__(
        self,
        excel_file="logs/home_changes.xlsx",
        json_file="logs/home_changes.json"
    ):
        """
            مقداردهی اولیه سیستم لاگ.

            در صورت نبود مسیرهای ذخیره‌سازی،
            پوشه‌های لازم ایجاد می‌شوند.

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

    # --------------------------------------------------
    # Excel
    # --------------------------------------------------

    def _init_excel(
        self
    ):
        def _init_excel(self):
            """
            ایجاد فایل Excel اولیه.

            اگر فایل Excel وجود نداشته باشد،
            یک فایل جدید با Headerهای مربوط
            به تغییرات صفحه اصلی ایجاد می‌شود.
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
            "Field",
            "Old Value",
            "New Value"
        ])

        wb.save(
            self.excel_file
        )

    # --------------------------------------------------
    # JSON
    # --------------------------------------------------

    def _init_json(
        self
    ):
        def _init_json(self):
            """
            ایجاد فایل JSON اولیه.

            در صورت نبود فایل،
            یک لیست خالی JSON ساخته می‌شود.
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

                indent=4

            )

    # --------------------------------------------------
    # Log Change
    # --------------------------------------------------

    def log_change(

        self,

        admin_id,

        admin_name,

        field,

        old_value,

        new_value

    ):
        """
            ثبت یک تغییر در صفحه اصلی.

            تغییر ابتدا در قالب یک رکورد استاندارد
            ساخته شده و سپس در Excel و JSON ذخیره می‌شود.

            Args:
                admin_id (int):
                    شناسه مدیر انجام‌دهنده تغییر.

                admin_name (str):
                    نام مدیر.

                field (str):
                    نام بخش تغییر یافته.

                old_value:
                    مقدار قبلی.

                new_value:
                    مقدار جدید.
            """

        now = datetime.now()

        record = {

            "date":
                now.strftime("%Y-%m-%d"),

            "time":
                now.strftime("%H:%M:%S"),

            "admin_id":
                admin_id,

            "admin_name":
                admin_name,

            "field":
                field,

            "old_value":
                old_value,

            "new_value":
                new_value

        }

        self._write_excel(
            record
        )

        self._write_json(
            record
        )

    # --------------------------------------------------

    def _write_excel(
        self,
        record
    ):
        """
            افزودن یک رکورد تغییر به فایل Excel.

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

            record["field"],

            record["old_value"],

            record["new_value"]

        ])

        wb.save(
            self.excel_file
        )

    # --------------------------------------------------

    def _write_json(
        self,
        record
    ):
        """
            افزودن یک رکورد تغییر به فایل JSON.

            Args:
                record (dict):
                    اطلاعات کامل تغییر.
            """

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

                indent=4

            )