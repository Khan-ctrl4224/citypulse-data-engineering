import unittest

from src.validation.weather_validator import validate_weather


def make_valid_weather():
    return {
        "current": {
            "time": "2026-08-16T15:15",
            "temperature_2m": 30.2,
            "relative_humidity_2m": 46,
            "precipitation": 0.0,
            "rain": 0.0,
            "wind_speed_10m": 16.4,
            "weather_code": 3,
        }
    }


class TestWeatherValidator(unittest.TestCase):

    def test_valid_weather(self):
        data = make_valid_weather()

        errors = validate_weather(data)

        self.assertEqual(errors, [])

    def test_missing_current(self):
        data = {}

        errors = validate_weather(data)

        self.assertTrue(any(error["rule"] == "schema" for error in errors))

    def test_missing_required_field(self):
        data = make_valid_weather()
        del data["current"]["temperature_2m"]

        errors = validate_weather(data)

        self.assertTrue(any(error["rule"] == "schema" for error in errors))

    def test_invalid_temperature_type(self):
        data = make_valid_weather()
        data["current"]["temperature_2m"] = "banana"

        errors = validate_weather(data)

        self.assertTrue(any(error["rule"] == "type" for error in errors))

    def test_invalid_humidity_range(self):
        data = make_valid_weather()
        data["current"]["relative_humidity_2m"] = 450

        errors = validate_weather(data)

        self.assertTrue(any(error["rule"] == "range" for error in errors))

    def test_negative_rain(self):
        data = make_valid_weather()
        data["current"]["rain"] = -20

        errors = validate_weather(data)

        self.assertTrue(any(error["rule"] == "range" for error in errors))

    def test_invalid_timestamp(self):
        data = make_valid_weather()
        data["current"]["time"] = "banana"

        errors = validate_weather(data)

        self.assertTrue(
            any(error["rule"] == "timestamp" for error in errors)
        )


if __name__ == "__main__":
    unittest.main()