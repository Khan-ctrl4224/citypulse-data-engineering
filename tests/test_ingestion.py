import json

from src.ingestion import ingest


def test_save_raw_data_creates_file(tmp_path, monkeypatch):
    monkeypatch.setattr(ingest, "BRONZE_DIR", tmp_path)

    data = {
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

    output_file, is_new = ingest.save_raw_data(data)

    assert is_new is True
    assert output_file.exists()

    saved_data = json.loads(output_file.read_text())

    assert saved_data == data


def test_save_raw_data_skips_duplicate(tmp_path, monkeypatch):
    monkeypatch.setattr(ingest, "BRONZE_DIR", tmp_path)

    data = {
        "current": {
            "time": "2026-08-16T18:00",
        }
    }

    first_file, first_is_new = ingest.save_raw_data(data)
    second_file, second_is_new = ingest.save_raw_data(data)

    assert first_is_new is True
    assert second_is_new is False
    assert first_file == second_file