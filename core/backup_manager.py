"""
Backup Manager Module

این ماژول مسئول مدیریت عملیات Backup در ربات است.

وظایف اصلی:
- ایجاد بکاپ از فایل‌های JSON
- نمایش لیست بکاپ‌ها
- بازگردانی فایل‌ها
- ساخت بکاپ کامل ZIP
- حذف بکاپ‌ها
- پاک‌سازی بکاپ‌های قدیمی
- ایجاد نقطه امن قبل از Restore
"""
from pathlib import Path
from datetime import datetime
import shutil
import zipfile


class BackupManager:
    """
        مدیریت سیستم Backup پروژه.

        این کلاس عملیات مربوط به ذخیره و بازیابی
        اطلاعات JSON را مدیریت می‌کند.

        Attributes:
            json_dir (Path):
                مسیر فایل‌های اصلی JSON.

            backup_dir (Path):
                مسیر ذخیره بکاپ‌ها.
        """

    def __init__(
        self,
        json_dir,
        backup_dir
    ):
        """
                سازنده کلاس BackupManager.

                Args:
                    json_dir (str):
                        مسیر پوشه اطلاعات اصلی.

                    backup_dir (str):
                        مسیر پوشه بکاپ‌ها.
                """

        self.json_dir = Path(json_dir)
        self.backup_dir = Path(backup_dir)

        self.backup_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def create_backup(
        self,
        file_name
    ):
        """
                ایجاد بکاپ از یک فایل مشخص.

                فایل موردنظر را در پوشه‌ای
                بر اساس تاریخ ذخیره می‌کند.

                Args:
                    file_name (str):
                        نام فایل JSON موردنظر.

                Returns:
                    str | None:
                        مسیر فایل بکاپ ساخته شده،
                        یا None در صورت نبود فایل.
                """

        source_file = (
            self.json_dir / file_name
        )

        if not source_file.exists():
            return None

        now = datetime.now()

        day_folder = (
            self.backup_dir /
            now.strftime("%Y-%m-%d")
        )

        day_folder.mkdir(
            parents=True,
            exist_ok=True
        )

        backup_name = (
            f"{now.strftime('%H-%M-%S')}_{file_name}"
        )

        backup_file = (
            day_folder / backup_name
        )

        shutil.copy2(
            source_file,
            backup_file
        )

        return str(backup_file)

    def get_backups(self):
        """
                دریافت لیست تمام بکاپ‌های موجود.

                Returns:
                    list:
                        لیستی شامل نام، مسیر،
                        حجم و تاریخ ایجاد بکاپ‌ها.
                """

        backups = []

        for file in self.backup_dir.rglob("*"):

            if file.is_file():

                backups.append({
                    "name": file.name,
                    "path": str(file),
                    "size": file.stat().st_size,
                    "created": datetime.fromtimestamp(
                        file.stat().st_mtime
                    )
                })

        backups.sort(
            key=lambda x: x["created"],
            reverse=True
        )

        return backups

    def restore_backup(
        self,
        backup_path,
        target_file
    ):
        """
               بازگردانی یک فایل از بکاپ.

               Args:
                   backup_path (str):
                       مسیر فایل بکاپ.

                   target_file (str):
                       نام فایل مقصد.

               Returns:
                   bool:
                       موفقیت یا شکست عملیات.
               """

        backup_file = Path(
            backup_path
        )

        if not backup_file.exists():
            return False

        target_path = (
            self.json_dir /
            target_file
        )

        shutil.copy2(
            backup_file,
            target_path
        )

        return True

    def create_full_zip_backup(self):
        """
                ایجاد یک بکاپ کامل از تمام فایل‌های JSON.

                تمام فایل‌های JSON موجود در پوشه اصلی
                در قالب یک فایل ZIP ذخیره می‌شوند.

                Returns:
                    str:
                        مسیر فایل ZIP ایجاد شده.
                """

        now = datetime.now()

        zip_name = (
            f"backup_{now.strftime('%Y%m%d_%H%M%S')}.zip"
        )

        zip_path = (
            self.backup_dir /
            zip_name
        )

        with zipfile.ZipFile(
            zip_path,
            "w",
            zipfile.ZIP_DEFLATED
        ) as zipf:

            for file in self.json_dir.glob(
                "*.json"
            ):

                zipf.write(
                    file,
                    arcname=file.name
                )

        return str(zip_path)

    def delete_backup(
        self,
        backup_path
    ):
        """
                حذف یک فایل بکاپ.

                Args:
                    backup_path (str):
                        مسیر فایل بکاپ.

                Returns:
                    bool:
                        True در صورت حذف موفق،
                        False در صورت نبود فایل.
                """

        backup_file = Path(
            backup_path
        )

        if not backup_file.exists():
            return False

        backup_file.unlink()

        return True

    def cleanup_old_backups(
        self,
        days=30
    ):
        """
               حذف بکاپ‌های قدیمی‌تر از تعداد روز مشخص.

               Args:
                   days (int):
                       تعداد روز مجاز نگهداری بکاپ.

               Returns:
                   int:
                       تعداد فایل‌های حذف شده.
               """

        deleted = 0

        now = datetime.now()

        for file in self.backup_dir.rglob("*"):

            if not file.is_file():
                continue

            age = (
                now -
                datetime.fromtimestamp(
                    file.stat().st_mtime
                )
            ).days

            if age > days:

                file.unlink()

                deleted += 1

        return deleted

    def restore_zip_backup(
            self,
            zip_path
    ):
        """
                بازگردانی یک بکاپ کامل ZIP.

                فایل ZIP را استخراج کرده و
                فایل‌های داخل آن را جایگزین
                اطلاعات فعلی می‌کند.

                Args:
                    zip_path (str):
                        مسیر فایل ZIP.

                Returns:
                    bool:
                        موفقیت یا شکست عملیات.
                """

        zip_file = Path(
            zip_path
        )

        if not zip_file.exists():
            return False

        with zipfile.ZipFile(
                zip_file,
                "r"
        ) as zipf:
            zipf.extractall(
                self.json_dir
            )

        return True

    def create_restore_backup(self):
        """
                ایجاد یک نقطه بازگشت قبل از Restore.

                قبل از عملیات Restore،
                وضعیت فعلی فایل‌های JSON را
                در یک ZIP جداگانه ذخیره می‌کند.

                Returns:
                    str:
                        مسیر فایل Backup قبل از Restore.
                """

        now = datetime.now()

        folder = (
                self.backup_dir /
                "before_restore"
        )

        folder.mkdir(
            parents=True,
            exist_ok=True
        )

        zip_name = (
            f"before_restore_"
            f"{now.strftime('%Y%m%d_%H%M%S')}.zip"
        )

        zip_path = (
                folder /
                zip_name
        )

        with zipfile.ZipFile(
                zip_path,
                "w",
                zipfile.ZIP_DEFLATED
        ) as zipf:
            for file in self.json_dir.glob(
                    "*.json"
            ):
                zipf.write(
                    file,
                    arcname=file.name
                )

        return str(zip_path)