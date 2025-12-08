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

## Quick Setup (Windows)

1. **Download or clone this repository** to your Windows machine.

2. **Open PowerShell** inside the project folder.

3. **Create a Python 3.11 virtual environment:**
   ```powershell
   python -m venv venv311
   ```

4. **Activate the virtual environment:**
   ```powershell
   .\venv311\Scripts\Activate.ps1
   ```
   If you get *"running scripts is disabled"* error:
   ```powershell
   Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```
   Then activate again:
   ```powershell
   .\venv311\Scripts\Activate.ps1
   ```

5. **Install dependencies:**
   ```powershell
   pip install --upgrade pip
   pip install pandas sqlalchemy requests python-dotenv
   ```

6. **Create the `.env` file**
   ```powershell
   notepad .env
   ```
   Add the following:
   ```
   OMDB_API_KEY=your_api_key_here
   DATABASE_URL=sqlite:///movies.db
   ```

7. **Initialize database schema:**
   ```powershell
   sqlite3 movies.db ".read schema.sql"
   ```

8. **Run the ETL pipeline (no API version):**
   ```powershell
   python etl_no_api.py
   ```

9. **Verify database load:**
   ```powershell
   python -c "import sqlite3; c=sqlite3.connect('movies.db'); \
   print('Movies:', c.execute('SELECT COUNT(*) FROM movies').fetchone()[0]); \
   print('Ratings:', c.execute('SELECT COUNT(*) FROM ratings').fetchone()[0]); \
   c.close()"
   ```

This will print:
```
Movies: 9742
Ratings: 100836
```

---


