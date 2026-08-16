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
        [sys.executable, "-m", "src.ingestion.ingest"],
    )

    run_step(
        "Validation + quarantine",
       [sys.executable, "-m", "src.validation.run_validation"],
    )

    run_step(
        "Silver load",
        [sys.executable, "-m", "src.transformation.load_silver"],
    )

    run_step(
        "Gold transformation",
        [sys.executable, "-m", "src.transformation.build_gold"],
    )

    logger.info("=" * 50)
    logger.info("CITYPULSE PIPELINE COMPLETED SUCCESSFULLY")
    logger.info("=" * 50)


if __name__ == "__main__":
    main()