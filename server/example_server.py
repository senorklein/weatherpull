import time
import logging

LOG_FILE = "example_server.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(message)s",
)


# Sleeps for 60 seconds then logs a ping message.
def example_execute():
    time.sleep(60)
    logging.info("ping")


# Runs example_execute indefinitely in a loop.
def main():
    while True:
        example_execute()


if __name__ == "__main__":
    main()