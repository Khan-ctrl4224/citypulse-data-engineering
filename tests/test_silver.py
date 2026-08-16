import json

import duckdb

from src.transformation import load_silver


def make_valid_weather():
    return {
        "latitude": 12.970123,
        "longitude": 77.56364,
        "current": {
            "time": "2026-08-16T18:00",
            "temperature_2m": 29.5,
            "relative_humidity_2m": 50,
            "precipitation": 0.0,
            "rain": 0.0,
            "wind_speed_10m": 15.0,
            "weather_code": 1,
        },
    }


def test_valid_weather_loads_into_silver(tmp_path):
    bronze_file = tmp_path / "weather_valid.json"

    bronze_file.write_text(
        json.dumps(make_valid_weather())
    )

    con = duckdb.connect(":memory:")

    try:
        load_silver.create_silver_table(con)

        processed = load_silver.load_weather_file(
            con,
            bronze_file,
        )

        assert processed is True

        result = con.execute("""
            SELECT
                observation_time,
                latitude,
                longitude,
                temperature_c,
                humidity_pct
            FROM weather_silver
        """).fetchone()

        assert result is not None
        assert (
            result[0].strftime("%Y-%m-%d %H:%M:%S")
            == "2026-08-16 18:00:00"
        )
        assert result[1] == 12.970123
        assert result[2] == 77.56364
        assert result[3] == 29.5
        assert result[4] == 50

    finally:
        con.close()


def test_invalid_weather_is_not_loaded(tmp_path):
    bronze_file = tmp_path / "weather_invalid.json"

    data = make_valid_weather()
    data["current"]["temperature_2m"] = "banana"

    bronze_file.write_text(
        json.dumps(data)
    )

    con = duckdb.connect(":memory:")

    try:
        load_silver.create_silver_table(con)

        processed = load_silver.load_weather_file(
            con,
            bronze_file,
        )

        assert processed is False

        result = con.execute("""
            SELECT COUNT(*)
            FROM weather_silver
        """).fetchone()

        assert result[0] == 0

    finally:
        con.close()