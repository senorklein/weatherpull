import uvicorn
from fastapi import FastAPI

from config import config
from handlers.ping import router as ping_router
from handlers.weather import router as weather_router
from dblogic import dbping, dbweather

dbping.create_table()
dbweather.create_table()

app = FastAPI()

app.include_router(ping_router)
app.include_router(weather_router)

if __name__ == "__main__":
    uvicorn.run(app, host=config["host"], port=config["port"])
