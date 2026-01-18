import sqlite3

conn = sqlite3.connect("movies.db")
cur = conn.cursor()

movies = cur.execute("SELECT COUNT(*) FROM movies").fetchone()[0]
ratings = cur.execute("SELECT COUNT(*) FROM ratings").fetchone()[0]

print("Movies:", movies)
print("Ratings:", ratings)

conn.close()
