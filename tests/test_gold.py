import duckdb

from src.transformation.build_gold import build_gold


def test_gold_daily_aggregation():
    con = duckdb.connect(":memory:")

    try:
        con.execute("""
            CREATE TABLE weather_silver (
                observation_time TIMESTAMP,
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

        con.executemany("""
            INSERT INTO weather_silver VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                "2026-08-16 10:00:00",
                12.970123,
                77.56364,
                30.0,
                40.0,
                1.0,
                0.5,
                15.0,
                1,
                "weather_1.json",
                "2026-08-16 10:05:00+00:00",
            ),
            (
                "2026-08-16 11:00:00",
                12.970123,
                77.56364,
                32.0,
                60.0,
                2.0,
                1.0,
                20.0,
                2,
                "weather_2.json",
                "2026-08-16 11:05:00+00:00",
            ),
            (
                "2026-08-16 12:00:00",
                12.970123,
                77.56364,
                28.0,
                50.0,
                0.0,
                0.0,
                10.0,
                3,
                "weather_3.json",
                "2026-08-16 12:05:00+00:00",
            ),
        ])

        result = build_gold(con)

        assert len(result) == 1

        row = result[0]

        assert row[0].strftime("%Y-%m-%d") == "2026-08-16"
        assert row[1] == 12.970123
        assert row[2] == 77.56364

        assert row[3] == 30.0
        assert row[4] == 28.0
        assert row[5] == 32.0

        assert row[6] == 50.0

        assert row[7] == 3.0
        assert row[8] == 1.5

        assert row[9] == 15.0

        assert row[10] == 3

    finally:
        con.close()