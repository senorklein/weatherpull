import sqlite3

DB_PATH = "app.db"


# Opens and returns a SQLite connection to the app database with row_factory set for dict-style access.
def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn
