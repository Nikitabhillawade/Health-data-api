import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "records.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS uploads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            row_count INTEGER,
            warning_count INTEGER,
            uploaded_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

def log_upload(filename, row_count, warning_count):
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "INSERT INTO uploads (filename, row_count, warning_count) VALUES (?, ?, ?)",
        (filename, row_count, warning_count)
    )
    conn.commit()
    conn.close()