# apitest2

A weather data API that periodically fetches hourly forecasts from the National Weather Service, stores them in a local SQLite database, and exposes an HTTP endpoint to query stored readings.

## System overview

The system runs two processes inside a single Docker container:

**Weather pull worker** (`server/weather_pull.py`)
Runs on startup and loops until 72 hours have elapsed. On each iteration it calls the NWS hourly forecast API for the configured location, converts all timestamps to UTC, and inserts the current day's hourly periods into the database. It then sleeps for `WORKER_PULL_INTERVAL_SECONDS` (default: 3600 seconds) before pulling again. Activity is written to `weather_pull.log`.

**FastAPI server** (`main.py`)
Serves the REST API on port 4001. On startup it ensures the required database tables exist, then begins accepting requests.

### Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/ping` | Health check — returns `{"message": "pong"}` |
| GET | `/weather` | Query stored weather readings |

#### GET /weather

Returns the high and low temperature for a given location, date, and hour from the local database.

Query parameters:

| Parameter | Type | Description |
|-----------|------|-------------|
| `lat` | float | Latitude |
| `lon` | float | Longitude |
| `date` | date | Date in `YYYY-MM-DD` format |
| `hour` | int | UTC hour (0–23) |

Response:

```json
{
  "high_temp": 72,
  "low_temp": 68,
  "unit": "F"
}
```

Returns `404` if no records exist for the given parameters.

### Database

SQLite is used for storage. The database file is persisted in the `sqlite_data` Docker volume so data survives container restarts.

### Configuration

All configuration can be overridden via environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `HOST` | `127.0.0.1` | Bind address for the API server |
| `PORT` | `4001` | Port for the API server |
| `WORKER_PULL_INTERVAL_SECONDS` | `3600` | Seconds between forecast pulls |

The default forecast location (lat `39.7456`, lon `-97.0892`) is set in `config.py`.

## Starting the system

### Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose

### Start

```bash
docker compose up --build
```

The API will be available at `http://localhost:4001`.

To run in the background:

```bash
docker compose up --build -d
```

### Stop

```bash
docker compose down
```

### View logs

```bash
# API and worker output
docker compose logs -f

# Weather pull worker log file
docker compose exec api cat weather_pull.log
```

### Override configuration

```bash
WORKER_PULL_INTERVAL_SECONDS=1800 docker compose up --build
```

## Running tests

```bash
pip install -r requirements.txt
pytest test/
```