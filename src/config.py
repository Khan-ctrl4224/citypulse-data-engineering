import os

# CityPulse configuration

LATITUDE = float(os.getenv("CITYPULSE_LATITUDE", "12.970123"))
LONGITUDE = float(os.getenv("CITYPULSE_LONGITUDE", "77.56364"))

TIMEZONE = os.getenv("CITYPULSE_TIMEZONE", "Asia/Kolkata")

WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"

BRONZE_DIR = "data/bronze/weather"
QUARANTINE_DIR = "data/quarantine/weather"
DATABASE_PATH = "data/database/citypulse.duckdb"