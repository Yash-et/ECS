import sqlite3
from pathlib import Path
DB_PATH = Path("database/history.db")

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            expression TEXT NOT NULL,
            result TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    columns = {
        row[1]
        for row in conn.execute("PRAGMA table_info(history)").fetchall()
    }

    if "source" not in columns:
        conn.execute(
            """
            ALTER TABLE history
            ADD COLUMN source TEXT NOT NULL DEFAULT 'Scientific'
            """
        )
    conn.commit()
    return conn
