# Movie Data Pipeline — tsworks Data Engineer Assignment

## Project summary
This repository contains a small ETL pipeline that ingests MovieLens CSV files (movies + ratings), transforms movie titles to extract release year, and loads the data into a SQLite database for analytics. OMDb enrichment (director, plot, box office) was attempted but paused due to free-API rate limits; the ETL works fully without that enrichment.

## Contents
- `etl_no_api.py` — Working ETL script (reads CSVs → transforms → loads into SQLite). Idempotent.
- `schema.sql` — SQL schema to create `movies` and `ratings` tables.
- `queries.sql` — Analytical SQL queries for the assignment questions.
- `movies.csv`, `ratings.csv` — Input files (MovieLens small/latest).
- `movies.db` — Resulting SQLite database (optional; can be generated).
- `.env` — Contains `OMDB_API_KEY` and `DATABASE_URL` (do not commit secrets).
- `omdb_cache_backup.json` — Backup of OMDb cache (if present).

## Quick setup (macOS / Linux)
1. Clone or copy this repo to your machine.
2. Create and activate the Python 3.11 environment:
   ```bash
   python3.11 -m venv venv311
   source venv311/bin/activate
   pip install --upgrade pip
   pip install pandas sqlalchemy requests python-dotenv

