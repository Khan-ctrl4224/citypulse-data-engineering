from src.transformation.db import get_connection


def build_gold():
    con = get_connection()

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

    result = con.execute("""
        SELECT *
        FROM weather_gold
        ORDER BY observation_date
    """).fetchall()

    print("Gold table built successfully")
    print("--------------------------------")
    print(f"Gold rows: {len(result)}")

    for row in result:
        print(row)

    con.close()


if __name__ == "__main__":
    build_gold()