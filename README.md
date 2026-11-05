# Daily News ETL

A lightweight ETL project that fetches recent news articles from the NewsAPI, transforms the raw payload into a structured tabular format, and loads the data into a PostgreSQL table.

## Overview

This project is designed to automate a simple data pipeline for news collection. It currently queries NewsAPI for articles related to Tesla and stores selected fields such as source, author, title, description, publication date, and the load timestamp in a database table.

## Project structure

- `main.py` – entry point that runs the ETL pipeline
- `pipeline.py` – orchestrates extraction, transformation, and loading
- `extract.py` – fetches news data from NewsAPI
- `transform.py` – cleans and reshapes the article data into a pandas DataFrame
- `load.py` – creates the target DB table and inserts rows into PostgreSQL
- `config.py` – loads environment variables for API and database configuration
- `requirements.txt` – Python dependencies for the project

## Pipeline flow

1. Extract
   - Calls the NewsAPI `everything` endpoint with the query `tesla`
   - Retrieves the `articles` list from the JSON response

2. Transform
   - Extracts relevant fields from each article:
     - `source`
     - `author`
     - `title`
     - `description`
     - `publishedAt`
   - Converts the cleaned records into a pandas DataFrame

3. Load
   - Connects to PostgreSQL using environment credentials
   - Creates the target table if it does not already exist
   - Inserts the transformed rows using `psycopg2.extras.execute_values`

## Requirements

- Python 3.x
- PostgreSQL database
- NewsAPI account with an API key
- Virtual environment recommended

## Setup

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the project root with the required values:

```env
NEWS_API_KEY=your_newsapi_key
DB_HOST=localhost
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_PORT=5432
TARGET_TABLE=daily_news
```

## Run the pipeline

From the project root:

```bash
python main.py
```

You can also run the pipeline module directly:

```bash
python pipeline.py
```

## Database behavior

The loader creates a table named by the `TARGET_TABLE` environment variable if it does not already exist. The table schema is structured as:

- `source` VARCHAR(500)
- `author` VARCHAR(500)
- `title` VARCHAR(500)
- `description` VARCHAR(500)
- `publishedat` TIMESTAMPTZ
- `load_date` TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP

## Notes

- The current implementation is configured to fetch news about Tesla specifically.
- If the API response contains no articles, the pipeline exits early without loading data.
- If the database connection or insert fails, the script prints an error message instead of crashing unexpectedly.

## Dependencies

The project uses:

- `requests` for NewsAPI requests
- `pandas` for DataFrame processing
- `python-dotenv` for environment variable loading
- `psycopg2-binary` for PostgreSQL connectivity

## Example usage

After the `.env` file is configured and dependencies are installed, running the ETL pipeline will gather the latest Tesla-related news and insert the records into your PostgreSQL database.
