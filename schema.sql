PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS movies (
  movie_id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  year INTEGER,
  genres TEXT,
  director TEXT,
  plot TEXT,
  box_office TEXT
);

CREATE TABLE IF NOT EXISTS ratings (
  rating_id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  movie_id INTEGER,
  rating REAL,
  timestamp INTEGER,
  FOREIGN KEY(movie_id) REFERENCES movies(movie_id)
);

