"""
Home Manager

مدیریت اطلاعات صفحه اصلی سایت.

وظایف:

- بارگذاری اطلاعات
- ذخیره اطلاعات
- اعتبارسنجی
- ایجاد Backup
- ثبت Audit Log
"""

from pathlib import Path
import json

from core.backup_manager import (
    BackupManager
)

from core.database import (
    Database
)


class HomeManager:
    """
    مدیریت اطلاعات صفحه اصلی سایت.
    """

    # --------------------------------------------------
    # Constructor
    # --------------------------------------------------

    def __init__(
        self,
        file_path="data/home.json"
    ):
        """
        ایجاد Manager صفحه اصلی.
        """

        self.file_path = Path(
            file_path
        )

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # ----------------------------------------------
        # Database
        # ----------------------------------------------

        self.db = Database()

        # ----------------------------------------------
        # Backup Manager
        # ----------------------------------------------

        self.backup = BackupManager(
            json_dir="data",
            backup_dir="backups"
        )

        # ----------------------------------------------
        # ایجاد فایل اولیه
        # ----------------------------------------------

        if not self.file_path.exists():

            self._create_default_file()

        # --------------------------------------------------
        # Create Default File
        # --------------------------------------------------

    def _create_default_file(
                self
        ):
            """
            ایجاد فایل اولیه صفحه اصلی.
            """

            data = {

                "title": "عنوان سایت",

                "description": "توضیحات سایت"

            }

            self.save(
                data
            )

        # --------------------------------------------------
        # Load Data
        # --------------------------------------------------

    def load(
                self
        ):
            """
            بارگذاری اطلاعات صفحه اصلی.
            """

            with open(

                    self.file_path,

                    "r",

                    encoding="utf-8"

            ) as f:
                return json.load(
                    f
                )

        # --------------------------------------------------
        # Save Data
        # --------------------------------------------------

    def save(
                self,
                data
        ):
            """
            ذخیره اطلاعات صفحه اصلی.
            """

            with open(

                    self.file_path,

                    "w",

                    encoding="utf-8"

            ) as f:
                json.dump(

                    data,

                    f,

                    ensure_ascii=False,

                    indent=4

                )

        # --------------------------------------------------
        # Get Website Title
        # --------------------------------------------------

    def get_title(
                self
        ):
            """
            دریافت عنوان فعلی سایت.
            """

            data = self.load()

            return data.get(
                "title",
                ""
            )

        # --------------------------------------------------
        # Get Website Description
        # --------------------------------------------------

    def get_description(
                self
        ):
            """
            دریافت توضیحات فعلی سایت.
            """

            data = self.load()

            return data.get(
                "description",
                ""
            )

        # --------------------------------------------------
        # Validate Title
        # --------------------------------------------------

    def validate_title(
                self,
                title
        ):
            """
            اعتبارسنجی عنوان سایت.
            """

            title = title.strip()

            if len(title) < 3:
                return False, "عنوان خیلی کوتاه است."

            if len(title) > 120:
                return False, "عنوان خیلی طولانی است."

            return True, ""

        # --------------------------------------------------
        # Validate Description
        # --------------------------------------------------

    def validate_description(
                self,
                description
        ):
            """
            اعتبارسنجی توضیحات سایت.
            """

            description = description.strip()

            if len(description) < 10:
                return False, "توضیحات خیلی کوتاه است."

            if len(description) > 1000:
                return False, "توضیحات خیلی طولانی است."

            return True, ""


    # --------------------------------------------------
    # Update Website Title
    # --------------------------------------------------

    def update_title(
        self,
        admin_id,
        admin_name,
        new_title
    ):
        """
        بروزرسانی عنوان سایت.

        مراحل:

        1- اعتبارسنجی
        2- جلوگیری از ذخیره مقدار تکراری
        3- تهیه Backup
        4- ذخیره اطلاعات
        5- ثبت Audit Log
        """

        # ----------------------------------------------
        # Validation
        # ----------------------------------------------

        status, error = self.validate_title(
            new_title
        )

        if not status:

            return False, error

        # ----------------------------------------------
        # Load Data
        # ----------------------------------------------

        data = self.load()

        old_title = data.get(
            "title",
            ""
        )

        # ----------------------------------------------
        # Duplicate Check
        # ----------------------------------------------

        if old_title == new_title:

            return False, "عنوان جدید با عنوان فعلی یکسان است."

        # ----------------------------------------------
        # Backup
        # ----------------------------------------------

        self.backup.create_backup(
            "home.json"
        )

        # ----------------------------------------------
        # Save
        # ----------------------------------------------

        data["title"] = new_title

        self.save(
            data
        )

        # ----------------------------------------------
        # Audit Log
        # ----------------------------------------------

        self.db.add_log(

            admin_id=admin_id,

            action="CHANGE_HOME_TITLE",

            target_file="home.json",

            target_id="title",

            old_value=old_title,

            new_value=new_title,

            description=(
                f"{admin_name} عنوان سایت را تغییر داد."
            )

        )

        # ----------------------------------------------
        # Success
        # ----------------------------------------------

        return True, {

            "old_title": old_title,

            "new_title": new_title

        }

    # --------------------------------------------------
    # Update Website Description
    # --------------------------------------------------

    def update_description(
        self,
        admin_id,
        admin_name,
        new_description
    ):
        """
        بروزرسانی توضیحات سایت.

        مراحل:

        1- اعتبارسنجی
        2- جلوگیری از ذخیره مقدار تکراری
        3- تهیه Backup
        4- ذخیره اطلاعات
        5- ثبت Audit Log
        """

        # ----------------------------------------------
        # Validation
        # ----------------------------------------------

        status, error = self.validate_description(
            new_description
        )

        if not status:

            return False, error

        # ----------------------------------------------
        # Load Data
        # ----------------------------------------------

        data = self.load()

        old_description = data.get(
            "description",
            ""
        )

        # ----------------------------------------------
        # Duplicate Check
        # ----------------------------------------------

        if old_description == new_description:

            return (
                False,
                "توضیحات جدید با مقدار فعلی یکسان است."
            )

        # ----------------------------------------------
        # Backup
        # ----------------------------------------------

        self.backup.create_backup(
            "home.json"
        )

        # ----------------------------------------------
        # Save
        # ----------------------------------------------

        data["description"] = new_description

        self.save(
            data
        )

        # ----------------------------------------------
        # Audit Log
        # ----------------------------------------------

        self.db.add_log(

            admin_id=admin_id,

            action="CHANGE_HOME_DESCRIPTION",

            target_file="home.json",

            target_id="description",

            old_value=old_description,

            new_value=new_description,

            description=(
                f"{admin_name} توضیحات سایت را تغییر داد."
            )

        )

        # ----------------------------------------------
        # Success
        # ----------------------------------------------

        return True, {

            "old_description": old_description,

            "new_description": new_description

        }






