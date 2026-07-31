import json
from pathlib import Path


class JsonManager:

    def __init__(self, json_dir):
        self.json_dir = Path(json_dir)

    def get_file_path(self, filename):
        return self.json_dir / filename

    def load_json(self, filename):

        file_path = self.get_file_path(
            filename
        )

        if not file_path.exists():
            return None

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:
            return json.load(f)

    def save_json(
        self,
        filename,
        data
    ):

        file_path = self.get_file_path(
            filename
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                ensure_ascii=False,
                indent=2
            )

        return True

    def get_items(
        self,
        filename
    ):

        return self.load_json(
            filename
        )

    def get_item_by_id(
        self,
        filename,
        item_id
    ):

        data = self.load_json(
            filename
        )

        if not data:
            return None

        for item in data:

            if item["id"] == item_id:
                return item

        return None

    def update_price(
            self,
            filename,
            item_id,
            new_price
    ):

        data = self.load_json(
            filename
        )

        if not data:
            return False

        if (
                isinstance(data, dict)
                and "plans" in data
        ):

            plans = data["plans"]

            for item in plans:

                if item["id"] == item_id:
                    old_price = item["price"]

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

        for item in data:

            if item["id"] == item_id:
                old_price = item["price"]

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