import datetime
from dataclasses import dataclass

from dblogic.database import get_connection


@dataclass
class WeatherLog:
    id: int | None
    latlong: str
    date: datetime.date
    hour: int
    temperature: int
    unit: str


# Creates the weather_log table if it does not already exist.
def create_table() -> None:
    conn = get_connection()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS weather_log (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                latlong     VARCHAR(20) NOT NULL,
                date        DATE NOT NULL,
                hour        INTEGER NOT NULL CHECK (hour >= 0),
                temperature INTEGER NOT NULL,
                unit        VARCHAR(10) NOT NULL
            )
        """)
        conn.commit()
    finally:
        conn.close()


# Inserts a WeatherLog row into the database and returns the new row's id.
def insert(entry: WeatherLog) -> int:
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            INSERT INTO weather_log (latlong, date, hour, temperature, unit)
            VALUES (?, ?, ?, ?, ?)
            """,
            (entry.latlong, entry.date.isoformat(), entry.hour, entry.temperature, entry.unit),
        )
        conn.commit()
        return cursor.lastrowid
    finally:
        conn.close()


# Queries weather_log for all records matching the given lat/lon string, date, and hour.
def select_by_latlong_date_hour(latlong: str, date: datetime.date, hour: int) -> list[WeatherLog]:
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT id, latlong, date, hour, temperature, unit
            FROM weather_log
            WHERE latlong = ? AND date = ? AND hour = ?
            """,
            (latlong, date.isoformat(), hour),
        ).fetchall()
        return [
            WeatherLog(
                id=row["id"],
                latlong=row["latlong"],
                date=datetime.date.fromisoformat(row["date"]),
                hour=row["hour"],
                temperature=row["temperature"],
                unit=row["unit"],
            )
            for row in rows
        ]
    finally:
        conn.close()