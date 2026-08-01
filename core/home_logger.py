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