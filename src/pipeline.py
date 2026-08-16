import subprocess
import sys


def run_step(name, command):
    print(f"\n{'=' * 50}")
    print(f"STARTING: {name}")
    print(f"{'=' * 50}")

    result = subprocess.run(command, check=False)

    if result.returncode != 0:
        print(f"❌ FAILED: {name}")
        sys.exit(result.returncode)

    print(f"✅ COMPLETED: {name}")


def main():
    run_step(
        "Bronze ingestion",
        [sys.executable, "src/ingestion/ingest.py"],
    )

    run_step(
        "Validation + quarantine",
        [sys.executable, "src/validation/run_validation.py"],
    )

    run_step(
        "Silver load",
        [sys.executable, "src/transformation/load_silver.py"],
    )

    run_step(
        "Gold transformation",
        [sys.executable, "src/transformation/build_gold.py"],
    )

    print("\n" + "=" * 50)
    print("🎉 CITYPULSE PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 50)


if __name__ == "__main__":
    main()