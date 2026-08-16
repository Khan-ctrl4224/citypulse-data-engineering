# 🌆 CityPulse — Production-Style Data Engineering Pipeline

CityPulse is an end-to-end data engineering pipeline that ingests real-world weather data from an external API, validates and processes the data through a **Medallion Architecture (Bronze → Silver → Gold)**, and produces analytics-ready datasets.

The project is designed to demonstrate how a modern data pipeline can be built with **Python, SQL, Docker, automated testing, CI/CD, and eventually AWS cloud services**.

---

## 🚀 Project Overview

CityPulse simulates a real-world data engineering workflow:

```text
Weather API
     │
     ▼
┌──────────────┐
│    BRONZE    │
│ Raw API Data │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│    SILVER    │
│  Validated   │
│  Structured  │
│     Data     │
└──────┬───────┘
       │
       ▼
┌──────────────┐
│     GOLD     │
│  Analytics   │
│    Tables    │
└──────────────┘

The pipeline currently runs locally using Python, SQLite and Docker, with AWS cloud integration planned as the next stage of development.

🎯 Objectives

The project demonstrates:

API-based data ingestion
Raw data storage
Data validation
Data quality checks
Quarantine handling for invalid records
ETL processing
Medallion architecture
SQL-based transformations
Analytics-ready data modeling
Idempotent pipeline execution
Automated testing
Docker containerization
Git & GitHub version control
CI/CD using GitHub Actions
AWS cloud deployment roadmap
🏗️ Architecture
Current Architecture
                ┌─────────────────┐
                │   Weather API   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Bronze Layer    │
                │ Raw JSON        │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Validation      │
                │ & Data Quality  │
                └───────┬─┬───────┘
                        │ │
              Valid ────┘ └──── Invalid
                │               │
                ▼               ▼
        ┌─────────────┐   ┌──────────────┐
        │ Silver      │   │ Quarantine   │
        │ Layer       │   │              │
        └──────┬──────┘   └──────────────┘
               │
               ▼
        ┌─────────────┐
        │ Gold Layer  │
        │ Analytics   │
        └─────────────┘
🥉 Bronze Layer

The Bronze layer stores the raw response received from the weather API.

Characteristics:

Raw JSON data
Immutable ingestion files
Timestamped records
Source data preserved for traceability

Example:

data/
└── bronze/
    └── weather/
        └── weather_YYYYMMDDTHHMM.json
🥈 Silver Layer

The Silver layer validates and structures the ingested data.

Responsibilities include:

Schema validation
Data type validation
Required field checks
Invalid record detection
Duplicate handling
Structured database storage

Invalid records are moved into the quarantine area rather than being silently discarded.

Valid Data
    │
    ▼
Silver Database


Invalid Data
    │
    ▼
Quarantine
🥇 Gold Layer

The Gold layer contains analytics-ready data.

The pipeline transforms Silver data into a clean weather analytics table containing fields such as:

Observation date
Temperature
Latitude
Longitude
Humidity
Wind speed
Weather metrics
Record counts

This layer is designed to be consumed by analytics tools, dashboards or downstream applications.

🛠️ Tech Stack
Technology	Purpose
Python	Pipeline development
Pandas	Data processing
SQL	Data transformation & querying
SQLite	Local analytical storage
REST API	Data ingestion
Pytest	Automated testing
Docker	Containerization
Git	Version control
GitHub	Source control
GitHub Actions	CI/CD
AWS	Planned cloud infrastructure
📁 Project Structure
citypulse-data-engineering/
│
├── src/
│   ├── ingestion/
│   ├── validation/
│   ├── transformation/
│   └── pipeline.py
│
├── tests/
│
├── data/
│   ├── bronze/
│   ├── quarantine/
│   ├── database/
│   └── logs/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── Dockerfile
├── .dockerignore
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
4. Run the pipeline
python -m src.pipeline

A successful execution should process data through:

Bronze Ingestion
       ↓
Validation
       ↓
Silver Load
       ↓
Gold Transformation
🐳 Running with Docker

Build the image:

docker build -t citypulse .

Run the pipeline:

docker run --rm citypulse

Docker provides a consistent environment for running the pipeline independent of the host machine.

🧪 Testing

The project uses pytest for automated testing.

Run:

python -m pytest -q

Tests are also executed automatically through GitHub Actions whenever changes are pushed to the main branch or a pull request is created.

🔄 CI/CD

CityPulse uses GitHub Actions to automatically:

Checkout the repository
Set up Python
Install dependencies
Execute the test suite
Git Push
   │
   ▼
GitHub Actions
   │
   ▼
Install Dependencies
   │
   ▼
Run Tests
   │
   ├── ✅ Pass
   │
   └── ❌ Fail

This helps prevent broken code from being merged into the project.

☁️ AWS Roadmap

The current version runs locally, but the architecture is intentionally designed to evolve into a cloud-based data platform.

Planned AWS Architecture
                 Weather API
                     │
                     ▼
               Amazon S3
              Bronze Layer
                     │
                     ▼
              AWS Glue / ETL
                     │
                     ▼
               Amazon S3
              Silver Layer
                     │
                     ▼
              AWS Glue / SQL
                     │
                     ▼
               Amazon S3
               Gold Layer
                     │
                     ▼
          Athena / Redshift
                     │
                     ▼
              Analytics

Planned AWS components:

Amazon S3
AWS Glue
AWS Lambda
AWS IAM
Amazon Athena
CloudWatch
EventBridge

The goal is to eventually run CityPulse as a scheduled cloud-based data pipeline rather than only as a local application.

🔐 Data Engineering Principles

CityPulse follows several production-oriented principles:

Data Quality

Invalid records are detected and isolated rather than silently processed.

Traceability

Raw Bronze data is preserved so that downstream transformations can be traced back to the original source.

Idempotency

Pipeline execution is designed so that processing the same input does not unnecessarily create duplicate analytical records.

Separation of Layers

Bronze, Silver and Gold layers have clearly separated responsibilities.

Automation

Testing and validation are automated through CI/CD.

Reproducibility

Docker provides a consistent runtime environment.

📈 Future Improvements

Planned improvements include:

 AWS S3 integration
 AWS Glue ETL jobs
 AWS Lambda ingestion
 AWS IAM security configuration
 Scheduled pipeline execution
 CloudWatch monitoring
 Amazon Athena analytics
 Data quality framework
 Pipeline retry mechanism
 More comprehensive test coverage
 Data visualization dashboard
 Infrastructure as Code
 Production deployment
👨‍💻 Author

Khan-ctrl4224

Aspiring Data Engineer focused on building production-oriented data pipelines using Python, SQL, Docker, cloud technologies and modern data engineering practices.

📌 Project Status

Current Stage: Local Production-Style Pipeline

Pipeline:
API → Bronze → Validation → Silver → Gold

Next Major Milestone:
Local Pipeline → AWS Cloud Data Platform

⭐ If you find the project interesting, feel free to explore the repository.