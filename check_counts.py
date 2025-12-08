import sqlite3

c = sqlite3.connect("movies.db")
print("Movies:", c.execute("SELECT COUNT(*) FROM movies").fetchone()[0])
print("Ratings:", c.execute("SELECT COUNT(*) FROM ratings").fetchone()[0])
c.close()
