from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

JSON_DIR = BASE_DIR / "assets" / "json"

BACKUP_DIR = BASE_DIR / "backups"

LOG_DIR = BASE_DIR / "logs"

SESSION_DIR = BASE_DIR / "sessions"

PASSWORD_FILE = (
    BASE_DIR /
    "config" /
    "password.txt"
)