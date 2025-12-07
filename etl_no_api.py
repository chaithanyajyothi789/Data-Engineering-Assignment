import re
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()
DB_URL = os.getenv('DATABASE_URL', 'sqlite:///movies.db')
engine = create_engine(DB_URL, future=True)

def parse_title_year(title):
    m = re.match(r'^(.*) \((\d{4})\)$', str(title).strip())
    if m:
        return m.group(1).strip(), int(m.group(2))
    return str(title).strip(), None

def run():
    print("Reading CSVs...")
    movies = pd.read_csv('movies.csv')
    ratings = pd.read_csv('ratings.csv')
    print("Movies rows:", len(movies), "Ratings rows:", len(ratings))

    print("Transforming movies (parsing title & year)...")
    rows = []
    for _, r in movies.iterrows():
        title_raw = r['title']
        title, year = parse_title_year(title_raw)
        rows.append({
            'movie_id': int(r['movieId']),
            'title': title,
            'year': year,
            'genres': r['genres'],
            'director': None,
            'plot': None,
            'box_office': None
        })
    df_movies = pd.DataFrame(rows)

    print("Loading movies into DB (INSERT OR REPLACE)...")
    with engine.begin() as conn:
        for _, row in df_movies.iterrows():
            # pass parameters as a single mapping (SQLAlchemy 2.0 style)
            conn.execute(text("""
                INSERT OR REPLACE INTO movies
                (movie_id,title,year,genres,director,plot,box_office)
                VALUES (:movie_id,:title,:year,:genres,:director,:plot,:box_office)
            """), row.to_dict())
        print("Clearing ratings and reloading...")
        conn.execute(text("DELETE FROM ratings"))

    # load ratings
    ratings = ratings.rename(columns={'userId':'user_id','movieId':'movie_id'})
    ratings.to_sql('ratings', engine, if_exists='append', index=False)
    print("Done. Movies loaded:", len(df_movies), "Ratings loaded:", len(ratings))

if __name__ == '__main__':
    run()
