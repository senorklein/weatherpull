import datetime

from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse

from dblogic.dbweather import select_by_latlong_date_hour

router = APIRouter()


# Looks up stored weather records for the given lat/lon, date, and hour, then returns the high and low temperatures found.
@router.get("/weather")
def weather(
    lat: float = Query(...),
    lon: float = Query(...),
    date: datetime.date = Query(...),
    hour: int = Query(...),
):
    records = select_by_latlong_date_hour(f"{lat},{lon}", date, hour)

    if not records:
        return JSONResponse(status_code=404, content={"error": "No records found"})

    # all the records should have the same hour
    assert all(r.hour == hour for r in records)
    # log all the records for debugging
    for r in records:
        print(f"Record: latlong={r.latlong}, date={r.date}, hour={r.hour}, temp={r.temperature}{r.unit}")

    high = max(records, key=lambda r: r.temperature)
    low = min(records, key=lambda r: r.temperature)

    return JSONResponse(status_code=200, content={
        "high_temp": high.temperature,
        "low_temp": low.temperature,
        "unit": high.unit,
    })