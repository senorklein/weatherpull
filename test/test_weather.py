from util.weather import get_hourly_forecast

lat = 39.7456
lon = -97.0892

def test_get_hourly_forecast_returns_periods():
    result = get_hourly_forecast(lat, lon)

    assert isinstance(result, list)
    assert len(result) > 0


def test_get_hourly_forecast_period_fields():
    result = get_hourly_forecast(lat, lon)

    for period in result:
        assert "startTime" in period
        assert "endTime" in period
        assert "number" in period
        assert "temperature" in period
        assert "temperatureUnit" in period


def test_get_hourly_forecast_field_types():
    result = get_hourly_forecast(lat, lon)

    for period in result:
        assert isinstance(period["startTime"], str)
        assert isinstance(period["endTime"], str)
        assert isinstance(period["number"], int)
        assert isinstance(period["temperature"], int)
        assert isinstance(period["temperatureUnit"], str)