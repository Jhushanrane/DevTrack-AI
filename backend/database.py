import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "devtrack.db"


def create_table():

    conn = sqlite3.connect(DB_PATH)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            result TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_analysis(username, result):

    create_table()

    conn = sqlite3.connect(DB_PATH)

    conn.execute(
        "INSERT INTO analysis_history (username, result) VALUES (?, ?)",
        (username, json.dumps(result))
    )

    conn.commit()
    conn.close()


def get_history():

    create_table()

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT * FROM analysis_history ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return [
        {
            "id": row["id"],
            "username": row["username"],
            "result": json.loads(row["result"]),
            "created_at": row["created_at"]
        }
        for row in rows
    ]