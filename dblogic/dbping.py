from dblogic.database import get_connection

# Creates the ping table if it does not already exist.
def create_table() -> None:
    conn = get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS ping (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                message   TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()
    finally:
        conn.close()


# Inserts a ping message into the ping table and returns the new row's id.
def insert_ping(message: str) -> int:
    conn = get_connection()
    try:
        cursor = conn.execute(
            "INSERT INTO ping (message) VALUES (?)", (message,)
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


# Retrieves all rows from the ping table as a list of dicts.
def select_all_pings() -> list[dict]:
    conn = get_connection()
    try:
        rows = conn.execute("SELECT * FROM ping").fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
