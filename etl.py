import pandas as pd
import requests

print("ETL STARTED")

# Step 1: Read CSVs
print("Reading CSV files...")
movies = pd.read_csv("movies.csv").head(5)
ratings = pd.read_csv("ratings.csv").head(5)

print("Movies read:", len(movies))
print("Ratings read:", len(ratings))

# Step 2: Test OMDb for first movie
print("Testing OMDb API...")
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("OMDB_API_KEY")
print("Using API key:", API_KEY)

first_movie = movies.iloc[0]
title = first_movie['title']
print("Querying OMDb for:", title)

# Clean title e.g., "Toy Story (1995)"
import re
m = re.match(r'^(.*) \((\d{4})\)$', title)
if m:
    title_clean = m.group(1)
    year = m.group(2)
else:
    title_clean = title
    year = None

params = {"t": title_clean, "apikey": API_KEY}
if year:
    params["y"] = year

r = requests.get("http://www.omdbapi.com/", params=params, timeout=10)
print("OMDb status:", r.status_code)

try:
    data = r.json()
    print("OMDb Response:", data)
except:
    print("Failed to parse OMDb JSON")

print("ETL FINISHED")
