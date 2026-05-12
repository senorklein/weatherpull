import datetime

from starlette.testclient import TestClient

from dblogic.dbweather import create_table
from logic.weather_pull import weather_pull
from main import app

lat = 39.7456
lon = -97.0892

client = TestClient(app)


def test_weather_handler():
    create_table()

    now_utc = datetime.datetime.now(datetime.timezone.utc)
    current_date = now_utc.date()
    current_hour = now_utc.hour

    weather_pull(lat, lon)

    response = client.get("/weather", params={
        "lat": lat,
        "lon": lon,
        "date": current_date.isoformat(),
        "hour": current_hour,
    })

    assert response.status_code == 200

    body = response.json()
    assert "high_temp" in body
    assert "low_temp" in body
    assert "unit" in body
    assert isinstance(body["high_temp"], int)
    assert isinstance(body["low_temp"], int)
    assert isinstance(body["unit"], str)
    assert body["high_temp"] >= body["low_temp"]