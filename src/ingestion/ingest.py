import json
from pathlib import Path
from urllib.request import urlopen

from src.config import (
    LATITUDE,
    LONGITUDE,
    TIMEZONE,
    WEATHER_API_URL,
    BRONZE_DIR,
)

from src.utils.logger import logger


BRONZE_DIR = Path(BRONZE_DIR)

API_URL = (
    f"{WEATHER_API_URL}"
    f"?latitude={LATITUDE}"
    f"&longitude={LONGITUDE}"
    "&current=temperature_2m,relative_humidity_2m,"
    "precipitation,rain,wind_speed_10m,weather_code"
    f"&timezone={TIMEZONE.replace('/', '%2F')}"
)


def fetch_weather():
    logger.info("Fetching weather data from API")

    try:
        with urlopen(API_URL, timeout=10) as response:
            data = json.load(response)

    except Exception:
        logger.exception("Failed to fetch weather data")
        raise

    logger.info("Weather data fetched successfully")
    return data


def save_raw_data(data):
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    source_timestamp = data["current"]["time"]
    safe_timestamp = source_timestamp.replace(":", "").replace("-", "")

    output_file = BRONZE_DIR / f"weather_{safe_timestamp}.json"

    if output_file.exists():
        logger.info("Observation already exists. Skipping: %s", output_file)
        return output_file, False

    with output_file.open("w") as file:
        json.dump(data, file, indent=2)

    logger.info("New observation saved: %s", output_file)
    return output_file, True


def main():
    weather_data = fetch_weather()
    save_raw_data(weather_data)


if __name__ == "__main__":
    main()