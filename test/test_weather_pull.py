import datetime

from dblogic.dbweather import WeatherLog, create_table
from logic.weather_pull import weather_pull

lat = 39.7456
lon = -97.0892


def test_weather_pull_returns_list():
    create_table()
    result = weather_pull(lat, lon)

    assert isinstance(result, list)
    assert len(result) > 0


def test_weather_pull_returns_weather_log_objects():
    create_table()
    result = weather_pull(lat, lon)

    for log in result:
        assert isinstance(log, WeatherLog)


def test_weather_pull_log_fields():
    create_table()
    result = weather_pull(lat, lon)

    for log in result:
        assert log.id is not None
        assert isinstance(log.id, int)
        assert log.latlong == f"{lat},{lon}"
        assert isinstance(log.date, datetime.date)
        assert isinstance(log.hour, int)
        assert isinstance(log.temperature, int)
        assert isinstance(log.unit, str)
        assert len(log.unit) > 0