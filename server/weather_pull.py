import time
import logging
import config
import logic.weather_pull as logic

LOG_FILE = "weather_pull.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(message)s",
)

_lat = float(config.config["weather_config"]["location"]["lat"])
_lon = float(config.config["weather_config"]["location"]["lon"])
_interval = config.config["worker_pull"]["interval_seconds"]


# Runs a single weather pull cycle, logs each inserted record, then sleeps for the configured interval.
def weather_pull():
    records = logic.weather_pull(_lat, _lon)
    logging.info(f"Pulled {len(records)} weather records")
    for r in records:
        logging.info(r)
    time.sleep(_interval)


# Runs weather_pull in a loop and exits automatically after 72 hours.
def main():
    time_start = time.time()
    while True:
        weather_pull()
        # if it's been 72  hours from time_start we should quit
        if time.time() - time_start > 72 * 3600:
            logging.info("72 hours have passed, stopping weather pull")
            break


if __name__ == "__main__":
    main()