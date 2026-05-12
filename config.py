import os

config = {
    "host": os.getenv("HOST", "127.0.0.1"),
    "port": int(os.getenv("PORT", 4001)),
    "weather_config":  {
                    "location": {
                        "lat": "39.7456",
                        "lon": "-97.0892"
                    }
    },
    "worker_pull": {
        "interval_seconds": int(os.getenv("WORKER_PULL_INTERVAL_SECONDS", 3600))
    }
}
