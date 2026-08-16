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
    with urlopen(API_URL) as response:
        return json.load(response)


def save_raw_data(data):
    BRONZE_DIR.mkdir(parents=True, exist_ok=True)

    source_timestamp = data["current"]["time"]
    safe_timestamp = source_timestamp.replace(":", "").replace("-", "")

    output_file = BRONZE_DIR / f"weather_{safe_timestamp}.json"

    if output_file.exists():
        return output_file, False

    with output_file.open("w") as file:
        json.dump(data, file, indent=2)

    return output_file, True


def main():
    weather_data = fetch_weather()
    output_file, is_new = save_raw_data(weather_data)

    if is_new:
        print(f"New observation saved: {output_file}")
    else:
        print(f"Observation already exists. Skipping: {output_file}")


if __name__ == "__main__":
    main()