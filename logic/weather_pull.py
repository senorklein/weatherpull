import datetime

from util import weather
from dblogic.dbweather import WeatherLog, insert


# Pulls hourly forecast data for the given coordinates, persists each period as a WeatherLog row, and returns the inserted records.
def weather_pull(lat: float, lon: float) -> list[WeatherLog]:
    latlong = f"{lat},{lon}"
    periods = weather.get_hourly_forecast(lat, lon)

    inserted: list[WeatherLog] = []
    for period in periods:
        log = WeatherLog(
            id=None,
            latlong=latlong,
            date=period["startTime"].date(),
            hour=period["hour"],
            temperature=period["temperature"],
            unit=period["temperatureUnit"],
        )
        log.id = insert(log)
        inserted.append(log)

    return inserted
