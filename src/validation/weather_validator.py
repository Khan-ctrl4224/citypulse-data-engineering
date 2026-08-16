from datetime import datetime


REQUIRED_FIELDS = [
    "time",
    "temperature_2m",
    "relative_humidity_2m",
    "precipitation",
    "rain",
    "wind_speed_10m",
    "weather_code",
]


def validate_weather(data):
    errors = []

    # -------------------------
    # 1. Schema validation
    # -------------------------
    if "current" not in data:
        errors.append({
            "rule": "schema",
            "message": "Missing 'current' object"
        })
        return errors

    current = data["current"]

    for field in REQUIRED_FIELDS:
        if field not in current:
            errors.append({
                "rule": "schema",
                "message": f"Missing required field: {field}"
            })

    # Stop here if required fields are missing.
    # Otherwise later checks could raise KeyError.
    if errors:
        return errors

    # -------------------------
    # 2. Null validation
    # -------------------------
    for field in REQUIRED_FIELDS:
        if current[field] is None:
            errors.append({
                "rule": "null",
                "message": f"Field cannot be null: {field}"
            })

    # -------------------------
    # 3. Type validation
    # -------------------------
    numeric_fields = [
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "rain",
        "wind_speed_10m",
        "weather_code",
    ]

    for field in numeric_fields:
        if not isinstance(current[field], (int, float)):
            errors.append({
                "rule": "type",
                "message": f"Field must be numeric: {field}"
            })

    # -------------------------
    # 4. Range validation
    # -------------------------
    if isinstance(current["relative_humidity_2m"], (int, float)):
        if not 0 <= current["relative_humidity_2m"] <= 100:
            errors.append({
                "rule": "range",
                "message": "Relative humidity must be between 0 and 100"
            })

    for field in ["precipitation", "rain", "wind_speed_10m"]:
        if isinstance(current[field], (int, float)):
            if current[field] < 0:
                errors.append({
                    "rule": "range",
                    "message": f"{field} cannot be negative"
                })

    if isinstance(current["temperature_2m"], (int, float)):
        if not -90 <= current["temperature_2m"] <= 60:
            errors.append({
                "rule": "range",
                "message": "Temperature is outside expected range"
            })

    # -------------------------
    # 5. Timestamp validation
    # -------------------------
    try:
        datetime.fromisoformat(current["time"])
    except (ValueError, TypeError):
        errors.append({
            "rule": "timestamp",
            "message": "Invalid ISO timestamp"
        })

    return errors