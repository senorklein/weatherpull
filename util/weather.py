import datetime
import requests

HEADERS = {"User-Agent": "(myweatherapp.com, contact@myweatherapp.com)"}


# Fetches the hourly weather forecast from the NWS API for the given coordinates and returns normalized period data.
def get_hourly_forecast(lat: float, lon: float) -> list[dict]:
    points_resp = requests.get(
        f"https://api.weather.gov/points/{lat},{lon}",
        headers=HEADERS,
        timeout=10,
    )
    print(points_resp.json())
    points_resp.raise_for_status()
    coord1 = points_resp.json()["properties"]["gridX"]
    coord2 = points_resp.json()["properties"]["gridY"]

    forecast_resp = requests.get(
        f"https://api.weather.gov/gridpoints/TOP/{coord1},{coord2}/forecast/hourly",
        headers=HEADERS,
        timeout=10,
    )
    forecast_resp.raise_for_status()
    periods = forecast_resp.json()["properties"]["periods"]

    return [
        {
            "startTime": (start_utc := datetime.datetime.fromisoformat(period["startTime"]).astimezone(datetime.timezone.utc)),
            "endTime": datetime.datetime.fromisoformat(period["endTime"]).astimezone(datetime.timezone.utc),
            "hour": start_utc.hour,
            "temperature": period["temperature"],
            "temperatureUnit": period["temperatureUnit"],
        }
        for period in periods
    ]