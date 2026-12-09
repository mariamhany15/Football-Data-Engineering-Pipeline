# Football Data Engineering Pipeline

## Project Overview

This project implements an end-to-end Data Engineering pipeline that extracts English Premier League match data from the football-data.org REST API, stores the raw API response as JSON, loads structured data into PostgreSQL, and performs SQL-based data quality validation.

The project focuses on building a relational data pipeline, handling structured and nested API data, and validating data integrity.

## Architecture

```text
football-data.org API
        |
        v
   Python Extraction
        |
        v
   Raw JSON Storage
    (Bronze Layer)
        |
        v
   Python Data Loading
        |
        v
   PostgreSQL Database
     (Silver Layer)
        |
        v
   SQL Data Validation
```

## Technologies Used

- **Python:** API extraction and data loading.
- **REST API:** Data extraction from football-data.org.
- **PostgreSQL:** Relational data storage.
- **SQL:** Data validation and integrity checks.
- **Git & GitHub:** Version control and project management.

## Project Structure

```text
Football-Data-Engineering-Pipeline/
│
├── data/
│   └── matches.json
│
├── sql/
│   └── validation/
│       ├── duplicate_checks.sql
│       ├── null_checks.sql
│       ├── relationship_checks.sql
│       ├── result_validation.sql
│       ├── row_counts.sql
│       └── score_validation.sql
│
├── .env
├── .gitignore
├── extract.py
├── load_data.py
└── requirements.txt
```

## Pipeline Steps

### 1. Data Extraction

- Connects to the football-data.org REST API.
- Retrieves English Premier League match data.
- Uses an API token stored in environment variables.
- Handles API responses and checks HTTP status codes.

### 2. Raw Data Storage (Bronze Layer)

- Saves the original API response as a JSON file.
- Preserves the raw data before relational loading.

### 3. Data Loading (Silver Layer)

- Uses Python to process nested JSON objects.
- Extracts and organizes entities into relational tables.
- Loads structured data into PostgreSQL.
- Handles duplicate records using conflict-handling logic.

Main database tables:

- Teams
- Matches
- Competitions
- Seasons
- Areas
- Referees
- Match Referees

### 4. Data Quality Validation

SQL scripts are used to validate:

- Row counts.
- Missing values.
- Duplicate records.
- Referential integrity.
- Negative or missing scores.
- Consistency between API match winners and calculated results.

## Setup and Execution

### Prerequisites

- Python 3.11+
- PostgreSQL
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mariamhany15/Football-Data-Engineering-Pipeline.git
cd Football-Data-Engineering-Pipeline
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
FOOTBALL_DATA_TOKEN=your_api_token

DB_HOST=localhost
DB_PORT=5432
DB_NAME=football_db
DB_USER=your_postgres_username
DB_PASSWORD=your_postgres_password
```

Do not commit your `.env` file or expose your API token.

### 5. Run the pipeline

Extract the data:

```bash
python extract.py
```

Load the data into PostgreSQL:

```bash
python load_data.py
```

### 6. Run SQL validation scripts

Execute the SQL scripts located in:

```text
sql/validation/
```

Use pgAdmin or another PostgreSQL client to inspect the validation results.

## Current Project Scope

This is the initial version of the pipeline, focused on API ingestion, raw data storage, relational data loading, and SQL-based data quality validation.

Future improvements may include:

- Gold Layer and dimensional modeling.
- Analytical queries and reporting.
- dbt for transformation and testing.
- Apache Airflow for workflow orchestration.
- PySpark for distributed data processing.
- CI/CD automation.

## Data Source

[football-data.org](https://www.football-data.org/)

