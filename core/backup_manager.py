from pathlib import Path
from datetime import datetime
import shutil
import zipfile


class BackupManager:

    def __init__(
        self,
        json_dir,
        backup_dir
    ):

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