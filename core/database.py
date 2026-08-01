
import sqlite3
from pathlib import Path


class Database:

    def __init__(self, db_path="data/history.db"):

        self.db_path = Path(db_path)

        self.db_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.conn = sqlite3.connect(
            self.db_path,
            check_same_thread=False
        )

        self.conn.row_factory = sqlite3.Row

        self.create_tables()

    def create_tables(self):

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE NOT NULL,
            username TEXT,
            full_name TEXT,
            role TEXT NOT NULL,
            is_active INTEGER DEFAULT 1,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS audit_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_id INTEGER,
            action TEXT,
            target_file TEXT,
            target_id TEXT,
            old_value TEXT,
            new_value TEXT,
            description TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS backups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            backup_name TEXT,
            backup_path TEXT,
            created_by INTEGER,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
            telegram_id INTEGER PRIMARY KEY,
            state TEXT,
            current_file TEXT,
            current_item_id TEXT,
            updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    # --------------------
    # ADMINS
    # --------------------

    def add_admin(
            self,
            telegram_id,
            username,
            full_name,
            role="admin"
    ):
        """
        افزودن یک ادمین جدید به دیتابیس.

        اگر telegram_id قبلاً وجود داشته باشد،
        رکورد جدید ایجاد نمی‌شود.
        """

        self.conn.execute(
            """
            INSERT OR IGNORE INTO admins
            (
                telegram_id,
                username,
                full_name,
                role
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                telegram_id,
                username,
                full_name,
                role
            )
        )

        self.conn.commit()

    def get_admin(
        self,
        telegram_id
    ):

        cursor = self.conn.execute(
            """
            SELECT *
            FROM admins
            WHERE telegram_id = ?
            AND is_active = 1
            """,
            (telegram_id,)
        )

        return cursor.fetchone()

    def get_all_admins(self):

        cursor = self.conn.execute(
            """
            SELECT *
            FROM admins
            ORDER BY id DESC
            """
        )

        return cursor.fetchall()

    def delete_admin(
        self,
        telegram_id
    ):

        self.conn.execute(
            """
            DELETE FROM admins
            WHERE telegram_id = ?
            """,
            (telegram_id,)
        )

        self.conn.commit()

    def update_role(
        self,
        telegram_id,
        role
    ):

        self.conn.execute(
            """
            UPDATE admins
            SET role = ?
            WHERE telegram_id = ?
            """,
            (
                role,
                telegram_id
            )
        )

        self.conn.commit()

    # --------------------
    # AUDIT LOGS
    # --------------------

    def add_log(
        self,
        admin_id,
        action,
        target_file="",
        target_id="",
        old_value="",
        new_value="",
        description=""
    ):

        self.conn.execute(
            """
            INSERT INTO audit_logs
            (
                admin_id,
                action,
                target_file,
                target_id,
                old_value,
                new_value,
                description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                admin_id,
                action,
                target_file,
                target_id,
                old_value,
                new_value,
                description
            )
        )

        self.conn.commit()

    def get_logs(
        self,
        limit=100
    ):

        cursor = self.conn.execute(
            """
            SELECT *
            FROM audit_logs
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,)
        )

        return cursor.fetchall()

    # --------------------
    # BACKUPS
    # --------------------

    def add_backup(
        self,
        backup_name,
        backup_path,
        created_by
    ):

        self.conn.execute(
            """
            INSERT INTO backups
            (
                backup_name,
                backup_path,
                created_by
            )
            VALUES (?, ?, ?)
            """,
            (
                backup_name,
                backup_path,
                created_by
            )
        )

        self.conn.commit()

    def get_backups(self):

        cursor = self.conn.execute(
            """
            SELECT *
            FROM backups
            ORDER BY id DESC
            """
        )

        return cursor.fetchall()

    # --------------------
    # SESSIONS
    # --------------------

    def set_session(
        self,
        telegram_id,
        state,
        current_file="",
        current_item_id=""
    ):

        self.conn.execute(
            """
            INSERT OR REPLACE INTO sessions
            (
                telegram_id,
                state,
                current_file,
                current_item_id,
                updated_at
            )
            VALUES
            (
                ?, ?, ?, ?,
                CURRENT_TIMESTAMP
            )
            """,
            (
                telegram_id,
                state,
                current_file,
                current_item_id
            )
        )

        self.conn.commit()

    def get_session(
        self,
        telegram_id
    ):

        cursor = self.conn.execute(
            """
            SELECT *
            FROM sessions
            WHERE telegram_id = ?
            """,
            (telegram_id,)
        )

        return cursor.fetchone()

    def clear_session(
        self,
        telegram_id
    ):

        self.conn.execute(
            """
            DELETE FROM sessions
            WHERE telegram_id = ?
            """,
            (telegram_id,)
        )

        self.conn.commit()

    def close(self):

        self.conn.close()

