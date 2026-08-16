import subprocess
import sys

from src.utils.logger import logger


def run_step(name, command):
    logger.info("=" * 50)
    logger.info("STARTING: %s", name)
    logger.info("=" * 50)

    result = subprocess.run(command, check=False)

    if result.returncode != 0:
        logger.error("FAILED: %s", name)
        sys.exit(result.returncode)

    logger.info("COMPLETED: %s", name)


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

    logger.info("=" * 50)
    logger.info("CITYPULSE PIPELINE COMPLETED SUCCESSFULLY")
    logger.info("=" * 50)


if __name__ == "__main__":
    main()