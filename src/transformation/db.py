from pathlib import Path

import duckdb


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = PROJECT_ROOT / "data" / "database" / "citypulse.duckdb"


def get_connection():
    return duckdb.connect(str(DATABASE_PATH))