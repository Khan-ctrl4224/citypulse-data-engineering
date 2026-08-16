import json
from datetime import datetime, timezone
from pathlib import Path

from weather_validator import validate_weather


BRONZE_DIR = Path("data/bronze/weather")
QUARANTINE_DIR = Path("data/quarantine/weather")


def quarantine_file(file_path, data, errors):
    QUARANTINE_DIR.mkdir(parents=True, exist_ok=True)

    existing_files = list(
        QUARANTINE_DIR.glob(f"{file_path.stem}_*.json")
    )

    if existing_files:
        print(f"   → Already quarantined: {file_path.name}")
        return

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    quarantine_path = (
        QUARANTINE_DIR / f"{file_path.stem}_{timestamp}.json"
    )

    quarantine_record = {
        "quarantined_at": datetime.now(timezone.utc).isoformat(),
        "source_file": file_path.name,
        "errors": errors,
        "record": data,
    }

    with quarantine_path.open("w") as file:
        json.dump(quarantine_record, file, indent=2)

    print(f"   → Quarantined: {quarantine_path}")


def validate_bronze_file(file_path):
    with file_path.open("r") as file:
        data = json.load(file)

    errors = validate_weather(data)

    if errors:
        print(f"\n❌ INVALID: {file_path.name}")

        for error in errors:
            print(f"   [{error['rule']}] {error['message']}")

        quarantine_file(file_path, data, errors)

        return False

    print(f"✅ VALID: {file_path.name}")
    return True


def main():
    files = sorted(BRONZE_DIR.glob("*.json"))

    if not files:
        print("No Bronze weather files found.")
        return

    valid_count = 0
    invalid_count = 0

    for file_path in files:
        if validate_bronze_file(file_path):
            valid_count += 1
        else:
            invalid_count += 1

    print("\nValidation summary")
    print("------------------")
    print(f"Valid records:     {valid_count}")
    print(f"Quarantined:       {invalid_count}")


if __name__ == "__main__":
    main()