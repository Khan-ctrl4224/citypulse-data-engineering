from src.transformation.db import get_connection
from src.utils.logger import logger


def build_gold():
    con = get_connection()

    try:
        logger.info("Building Gold weather analytics table")

        con.execute("""
            CREATE OR REPLACE TABLE weather_gold AS
            SELECT
                CAST(observation_time AS DATE) AS observation_date,
                latitude,
                longitude,

                ROUND(AVG(temperature_c), 2) AS avg_temperature_c,
                ROUND(MIN(temperature_c), 2) AS min_temperature_c,
                ROUND(MAX(temperature_c), 2) AS max_temperature_c,

                ROUND(AVG(humidity_pct), 2) AS avg_humidity_pct,

                ROUND(SUM(precipitation_mm), 2) AS total_precipitation_mm,
                ROUND(SUM(rain_mm), 2) AS total_rain_mm,

                ROUND(AVG(wind_speed_kmh), 2) AS avg_wind_speed_kmh,

                COUNT(*) AS observation_count

            FROM weather_silver

            GROUP BY
                CAST(observation_time AS DATE),
                latitude,
                longitude

            ORDER BY observation_date
        """)

        logger.info("Gold table built successfully")

        result = con.execute("""
            SELECT *
            FROM weather_gold
            ORDER BY observation_date
        """).fetchall()

        logger.info("Gold rows: %d", len(result))

        for row in result:
            logger.info("Gold record: %s", row)

    finally:
        con.close()
        logger.info("Gold database connection closed")


if __name__ == "__main__":
    build_gold()