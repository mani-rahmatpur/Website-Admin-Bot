import json
from pathlib import Path


class JsonManager:

    def __init__(self, json_dir):
        self.json_dir = Path(json_dir)

    def get_file_path(
            self,
            filename: str
    ) -> Path:
        """
        تولید مسیر کامل فایل.

        Args:
            filename (str):
                نام فایل JSON.

        Returns:
            Path:
                مسیر کامل فایل.
        """

        return self.json_dir / filename

    def load_json(
            self,
            filename: str
    ) -> dict | list | None:
        """
        بارگذاری اطلاعات از فایل JSON.

        Args:
            filename (str):
                نام فایل.

        Returns:
            dict | list | None:
                اطلاعات فایل یا None.
        """

        file_path = self.get_file_path(
            filename
        )

        if not file_path.exists():
            return None

        try:

            with open(
                    file_path,
                    "r",
                    encoding="utf-8"
            ) as file:

                return json.load(
                    file
                )

        except (
                json.JSONDecodeError,
                OSError
        ):

            return None

    def save_json(
            self,
            filename: str,
            data: dict | list
    ) -> bool:
        """
        ذخیره اطلاعات در فایل JSON.

        Args:
            filename (str):
                نام فایل.

            data (dict | list):
                اطلاعات قابل ذخیره.

        Returns:
            bool:
                نتیجه عملیات ذخیره.
        """

        file_path = self.get_file_path(
            filename
        )

        try:

            with open(
                    file_path,
                    "w",
                    encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            return True

        except OSError:

            return False

    def get_items(
            self,
            filename: str
    ) -> dict | list | None:
        """
        دریافت تمام اطلاعات فایل.
        """

        return self.load_json(
            filename
        )

    def get_item_by_id(
            self,
            filename: str,
            item_id: int
    ) -> dict | None:
        """
        جستجوی یک آیتم بر اساس شناسه.
        """

        data = self.load_json(
            filename
        )

        if not data:
            return None

        if isinstance(
                data,
                dict
        ):

            items = data.get(
                "plans",
                []
            )

        else:

            items = data

        for item in items:

            if item.get(
                    "id"
            ) == item_id:
                return item

        return None

    def update_price(
            self,
            filename: str,
            item_id: int,
            new_price: str
    ) -> dict | bool:
        """
        بروزرسانی قیمت یک پلن.
        """

        data = self.load_json(
            filename
        )

        if not data:
            return False

        if isinstance(
                data,
                dict
        ):

            items = data.get(
                "plans",
                []
            )

        else:

            items = data

        for item in items:

            if item.get(
                    "id"
            ) == item_id:
                old_price = item.get(
                    "price"
                )

                item["price"] = str(
                    new_price
                )

                self.save_json(
                    filename,
                    data
                )

                return {
                    "old_price": old_price,
                    "new_price": str(
                        new_price
                    )
                }

        return False