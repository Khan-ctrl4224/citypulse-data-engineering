import json
from datetime import datetime, timezone
from pathlib import Path

from src.transformation.db import get_connection
from src.validation.weather_validator import validate_weather
from src.utils.logger import logger


PROJECT_ROOT = Path(__file__).resolve().parents[2]
BRONZE_DIR = PROJECT_ROOT / "data" / "bronze" / "weather"


def create_silver_table(con):
    con.execute("""
        CREATE TABLE IF NOT EXISTS weather_silver (
            observation_time TIMESTAMP PRIMARY KEY,
            latitude DOUBLE,
            longitude DOUBLE,
            temperature_c DOUBLE,
            humidity_pct DOUBLE,
            precipitation_mm DOUBLE,
            rain_mm DOUBLE,
            wind_speed_kmh DOUBLE,
            weather_code INTEGER,
            source_file VARCHAR,
            ingested_at TIMESTAMPTZ
        )
    """)

    logger.info("Silver table ready")


def load_weather_file(con, file_path):
    with file_path.open("r") as file:
        data = json.load(file)

    errors = validate_weather(data)

    if errors:
        logger.warning(
            "SKIPPED: %s (failed validation)",
            file_path.name
        )
        return False

    current = data["current"]

    con.execute("""
        INSERT OR IGNORE INTO weather_silver (
            observation_time,
            latitude,
            longitude,
            temperature_c,
            humidity_pct,
            precipitation_mm,
            rain_mm,
            wind_speed_kmh,
            weather_code,
            source_file,
            ingested_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        current["time"],
        data["latitude"],
        data["longitude"],
        current["temperature_2m"],
        current["relative_humidity_2m"],
        current["precipitation"],
        current["rain"],
        current["wind_speed_10m"],
        current["weather_code"],
        file_path.name,
        datetime.now(timezone.utc),
    ))

    logger.info(
        "PROCESSED: %s",
        file_path.name
    )

    return True


def main():
    con = get_connection()

    try:
        create_silver_table(con)

        files = sorted(BRONZE_DIR.glob("*.json"))

        processed = 0

        for file_path in files:
            if load_weather_file(con, file_path):
                processed += 1

        result = con.execute("""
            SELECT COUNT(*)
            FROM weather_silver
        """).fetchone()

        logger.info("Silver load complete")
        logger.info("Files processed: %d", processed)
        logger.info("Silver rows: %d", result[0])

    finally:
        con.close()
        logger.info("Silver database connection closed")


if __name__ == "__main__":
    main()