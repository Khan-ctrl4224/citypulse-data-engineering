# 🌆 CityPulse — End-to-End Data Engineering Pipeline

CityPulse is a production-style end-to-end data engineering pipeline that ingests real-world weather data from an external API, validates data quality, processes it through a Medallion Architecture, and produces analytics-ready datasets.

The project demonstrates practical data engineering concepts including API ingestion, data quality validation, quarantine handling, idempotent processing, SQL transformations, DuckDB, automated testing, Docker containerization, CI/CD, structured logging, and reproducible execution.

---

## 🚀 Project Overview

CityPulse follows a Bronze → Silver → Gold data architecture.

```text
                    🌦️ Weather API
                          │
                          ▼
                ┌───────────────────┐
                │ Bronze Ingestion  │
                │ Raw JSON Data     │
                └─────────┬─────────┘
                          │
                          ▼
                ┌───────────────────┐
                │ Validation &      │
                │ Data Quality      │
                └───────┬─────┬─────┘
                        │     │
                    VALID     INVALID
                        │     │
                        ▼     ▼
                ┌──────────┐ ┌────────────┐
                │  Silver  │ │ Quarantine │
                │  DuckDB  │ │ Invalid    │
                │  Table   │ │ Records    │
                └────┬─────┘ └────────────┘
                     │
                     ▼
                ┌──────────┐
                │   Gold   │
                │ Analytics│
                │  Table   │
                └──────────┘


🎯 What the Project Demonstrates

-REST API data ingestion
-Raw data preservation
-Timestamped Bronze storage
-Data validation and quality checks
-Invalid-record quarantine
-Idempotent ingestion and loading
-Medallion Architecture
-SQL-based transformations
-DuckDB analytical storage
-Structured logging
-Error handling and API timeout protection
-Automated testing with Pytest
-Docker containerization
-Git and GitHub version control
-GitHub Actions CI
-Reproducible pipeline execution


🏗️ Architecture

🥉 Bronze Layer — Raw Data

The Bronze layer stores the raw response received from the weather API.

Each observation is stored as a timestamped JSON file.

data/
└── bronze/
    └── weather/
        ├── weather_YYYYMMDDTHHMM.json
        └── ...


Characteristics

-Raw JSON preserved
-Timestamp-based filenames
-Source data remains available for traceability
-Duplicate observations are skipped
-API failures are logged and surfaced

Example:

Observation already exists.
Skipping: weather_20260817T1500.json

This makes repeated pipeline execution safe and idempotent.


🧪 Validation & Data Quality

Before entering the Silver layer, every Bronze record is validated.

The validation layer checks for issues such as:

-Required fields
-Numeric data types
-Valid ranges
-Valid timestamps
-Weather measurement consistency

Invalid records are not silently discarded.

Instead, they are identified and moved to the quarantine workflow.

Example validation failures:

[type] Field must be numeric: temperature_2m
[range] Relative humidity must be between 0 and 100
[range] rain cannot be negative
[timestamp] Invalid ISO timestamp

Example result:

Valid records: 7
Quarantined: 1

This ensures poor-quality data does not enter downstream analytical tables.


🥈 Silver Layer — Structured Data

Validated weather observations are loaded into DuckDB.

The Silver table contains structured fields including:

-Observation timestamp
-Latitude
-Longitude
-Temperature
-Relative humidity
-Precipitation
-Rain
-Wind speed
-Weather code
-Source filename
-Ingestion timestamp

The Silver layer provides a clean and structured representation of the raw API data.

Duplicate observations are prevented using the observation timestamp as the primary key together with idempotent loading logic.


🥇 Gold Layer — Analytics

The Gold layer transforms Silver data into analytics-ready daily weather summaries.

The Gold table calculates:

-Average temperature
-Minimum temperature
-Maximum temperature
-Average humidity
-Total precipitation
-Total rainfall
-Average wind speed
-Observation count

Data is aggregated by:

-Observation Date
-Latitude
-Longitude

Example:

observation_date | avg_temperature_c | min_temperature_c
---------------------------------------------------------
2026-08-16       | 28.64             | 25.50
2026-08-17       | 30.30             | 30.30

The resulting dataset can be consumed by analytics tools, dashboards, or downstream applications.


🔄 End-to-End Pipeline

The complete pipeline is orchestrated through:

src.pipeline

Execution flow:

1. Bronze ingestion
        ↓
2. Validation + quarantine
        ↓
3. Silver loading
        ↓
4. Gold transformation

Each stage logs its start, completion, and failures.

If a stage fails, the pipeline exits with the corresponding error status rather than continuing with potentially invalid downstream data.


🛠️ Technology Stack
Technology	Purpose
Python 3.12	Pipeline development
DuckDB	Analytical database
SQL	Data transformation and aggregation
REST API	Weather data ingestion
Pytest	Automated testing
Docker	Containerized execution
Git	Version control
GitHub	Source code hosting
GitHub Actions	Continuous Integration
Bash	Portable pipeline execution


📁 Project Structure
citypulse-data-engineering/
│
├── src/
│   ├── ingestion/
│   │   └── ingest.py
│   │
│   ├── validation/
│   │   ├── run_validation.py
│   │   └── weather_validator.py
│   │
│   ├── transformation/
│   │   ├── db.py
│   │   ├── load_silver.py
│   │   └── build_gold.py
│   │
│   ├── utils/
│   │   └── logger.py
│   │
│   ├── config.py
│   └── pipeline.py
│
├── tests/
│   ├── test_ingestion.py
│   ├── test_weather_validator.py
│   ├── test_silver.py
│   └── test_gold.py
│
├── scripts/
│   └── run_pipeline.sh
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── .dockerignore
├── .gitignore
├── requirements.txt
└── README.md


▶️ Running Locally
1. Clone the repository
git clone https://github.com/Khan-ctrl4224/citypulse-data-engineering.git
cd citypulse-data-engineering

2. Create a virtual environment
python3 -m venv .venv
source .venv/bin/activate

3. Install dependencies
pip install -r requirements.txt

4. Run the test suite
python -m pytest -q

Expected result:

12 passed
5. Run the pipeline
python -m src.pipeline


⚡ Portable Pipeline Runner

CityPulse also provides a portable Bash runner:

./scripts/run_pipeline.sh

The script:

Resolves the project root automatically
Activates the project virtual environment
Executes the complete pipeline

This avoids requiring the user to manually activate the environment before running CityPulse.


🐳 Docker

CityPulse can run inside a containerized Python environment.

Build the image
docker build -t citypulse .
Run the test suite inside Docker
docker run --rm citypulse python -m pytest -q
Run the complete pipeline inside Docker
docker run --rm citypulse

Docker provides a reproducible execution environment independent of the host Python installation.


🧪 Testing

CityPulse uses Pytest for automated testing.

The test suite covers:

-Weather ingestion
-Ingestion idempotency
-Weather validation
-Invalid data handling
-Silver transformation
-Gold transformation

Run:

python -m pytest -q

Current test result:

12 passed

The same test suite is executed inside the Docker image.


🔁 Idempotency

A key property of the pipeline is safe repeated execution.

When the ingestion process receives an observation that already exists, the pipeline detects it and skips creating a duplicate Bronze file.

Example:

Observation already exists.
Skipping: data/bronze/weather/weather_20260817T1500.json

Silver loading also uses duplicate-safe insertion logic.

This allows the pipeline to be executed repeatedly without unnecessarily duplicating analytical records.


🛡️ Error Handling

The ingestion layer includes timeout and error handling around external API requests.

If the weather API fails, the pipeline logs the failure and stops the ingestion stage instead of silently continuing with incomplete data.

Example:

Fetching weather data from API
Weather data fetched successfully

or, during failure:

ERROR | API failed
ERROR | Failed to fetch weather data

This provides clearer operational visibility when external dependencies fail.


📊 Observability

CityPulse uses structured application logging throughout the pipeline.

Pipeline stages are clearly marked:

==================================================
STARTING: Bronze ingestion
==================================================
...
COMPLETED: Bronze ingestion
==================================================
STARTING: Validation + quarantine
==================================================
...
COMPLETED: Validation + quarantine
==================================================
STARTING: Silver load
==================================================
...
COMPLETED: Silver load
==================================================
STARTING: Gold transformation
==================================================
...
COMPLETED: Gold transformation
==================================================
CITYPULSE PIPELINE COMPLETED SUCCESSFULLY
==================================================

Logs provide visibility into:

Pipeline stages
API activity
Validation results
Quarantined records
Silver records processed
Gold records generated
Database lifecycle
Pipeline failures


🔄 CI/CD

CityPulse uses GitHub Actions for continuous integration.

The workflow runs when changes are pushed to main or when a pull request targets main.

The CI pipeline:

Git Push / Pull Request
          │
          ▼
   GitHub Actions
          │
          ▼
   Checkout Repository
          │
          ▼
   Setup Python 3.12
          │
          ▼
 Install Dependencies
          │
          ▼
    Run Pytest
          │
      ┌───┴───┐
      ▼       ▼
    PASS     FAIL

This ensures that automated tests are executed against code changes before they are considered ready.


🔐 Engineering Principles
Data Quality

Invalid records are detected and isolated instead of being silently processed.

Traceability

Raw Bronze data is preserved, allowing downstream records to be traced back to their original source.

Idempotency

Repeated pipeline execution does not unnecessarily create duplicate observations.

Separation of Concerns

Each pipeline layer has a clearly defined responsibility:

Bronze  → Raw data
Silver  → Validated structured data
Gold    → Analytics-ready data
Reproducibility

Docker provides a consistent runtime environment.

Automation

Testing and continuous integration reduce the risk of introducing broken pipeline changes.

Fail-Fast Execution

Pipeline stages stop when a critical step fails rather than continuing with potentially invalid downstream data.


📈 Project Results

The completed CityPulse pipeline demonstrates a complete local data engineering workflow:

External API
     ↓
Raw ingestion
     ↓
Data quality validation
     ↓
Invalid record quarantine
     ↓
Structured DuckDB storage
     ↓
SQL-based analytical transformation
     ↓
Analytics-ready Gold dataset

The project has been tested through:

12 automated tests
Dockerized execution
GitHub Actions CI
Repeated pipeline execution
Idempotency checks
Invalid-data quarantine testing
API failure handling


🚧 Future Extensions

CityPulse is intentionally kept as a focused local production-style pipeline.

Possible future extensions include:

Scheduled execution
More extensive data quality rules
Pipeline retry strategies
Dashboard integration
Additional weather metrics
Historical dataset expansion
Infrastructure automation

Cloud technologies and larger distributed-data architectures will be explored separately in future data engineering projects.


👨‍💻 Author

Khan-ctrl4224

Aspiring Data Engineer focused on building production-oriented data pipelines using Python, SQL, databases, Docker, cloud technologies, and modern data engineering practices.


⭐ Project Status

Status: Completed — Local Production-Style Data Pipeline

Final Architecture
Weather API
     ↓
Bronze
     ↓
Validation
 ┌───┴────┐
 ▼        ▼
Silver  Quarantine
 │
 ▼
Gold
Core Stack
Python
   +
SQL
   +
DuckDB
   +
Pytest
   +
Docker
   +
GitHub Actions

CityPulse demonstrates the complete lifecycle of ingesting, validating, transforming, testing, and operationalizing an end-to-end data pipeline.
