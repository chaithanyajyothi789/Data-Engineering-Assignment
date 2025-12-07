import os, time, json, re
import pandas as pd
import requests
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OMDB_API_KEY")
DB_URL = os.getenv("DATABASE_URL", "sqlite:///movies.db")
engine = create_engine(DB_URL)

CACHE_FILE = "omdb_cache.json"
cache = {}
if os.path.exists(CACHE_FILE):
    try:
        cache = json.load(open(CACHE_FILE))
    except:
        cache = {}

def split_title_year(title):
    m = re.match(r'^(.*) \((\d{4})\)$', title.strip())
    if m:
        return m.group(1).strip(), int(m.group(2))
    return title.strip(), None

def get_movie_details(title, year=None):
    key = f"{title}|{year}"
    if key in cache:
        return cache[key]
    params = {"apikey": API_KEY, "t": title}
    if year:
        params["y"] = year
    try:
        r = requests.get("http://www.omdbapi.com/", params=params, timeout=5)
        data = r.json() if r.status_code == 200 else {}
    except Exception:
        data = {}
    cache[key] = data
    try:
        json.dump(cache, open(CACHE_FILE, "w"))
    except:
        pass
    time.sleep(0.15)
    return data

def extract():
    movies = pd.read_csv("movies.csv")
    ratings = pd.read_csv("ratings.csv")
    return movies, ratings

def transform(movies_df):
    out = []
    for i, (_, r) in enumerate(movies_df.iterrows()):
        if i >= 20:
            break
        mid = int(r['movieId'])
        title, year = split_title_year(r['title'])
        omdb = get_movie_details(title, year)
        ...

    out = []
    for _, r in movies_df.iterrows():
        mid = int(r['movieId'])
        title, year = split_title_year(r['title'])
        omdb = get_movie_details(title, year)
        director = omdb.get('Director') if omdb.get('Response')=='True' else None
        plot = omdb.get('Plot') if omdb.get('Response')=='True' else None
        box_office = omdb.get('BoxOffice') if omdb.get('Response')=='True' else None
        out.append({
            "movie_id": mid,
            "title": title,
            "year": year,
            "genres": r['genres'],
            "director": director,
            "plot": plot,
            "box_office": box_office
        })
    return pd.DataFrame(out)

def load(movies_df, ratings_df):
    with engine.begin() as conn:
        for _, row in movies_df.iterrows():
            conn.execute(text("""
                INSERT OR REPLACE INTO movies
                (movie_id,title,year,genres,director,plot,box_office)
                VALUES (:movie_id,:title,:year,:genres,:director,:plot,:box_office)
            """), **row.to_dict())
        conn.execute(text("DELETE FROM ratings"))
    ratings_df = ratings_df.rename(columns={'userId':'user_id','movieId':'movie_id'})
    ratings_df.to_sql('ratings', engine, if_exists='append', index=False)
    print("Loaded movies and ratings.")

def main():
    if not API_KEY or API_KEY == "YOUR_OMDB_KEY_HERE":
        print("WARNING: OMDB_API_KEY is missing or placeholder. Edit .env and add your real key.")
    movies, ratings = extract()
    movies_enriched = transform(movies)
    load(movies_enriched, ratings)
    print("ETL finished.")

if __name__ == '__main__':
    main()
