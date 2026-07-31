class JsonManager:
    """
    مدیریت فایل‌های JSON پروژه.
    """

    def __init__(
        self,
        json_dir: str
    ) -> None:

        self.json_dir = Path(
            json_dir
        )

        self.json_dir.mkdir(
            parents=True,
            exist_ok=True
        )