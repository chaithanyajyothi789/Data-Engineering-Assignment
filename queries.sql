-- 1) Movie with the highest average rating
SELECT m.title, ROUND(AVG(r.rating), 3) AS avg_rating
FROM ratings r
JOIN movies m ON r.movie_id = m.movie_id
GROUP BY m.movie_id
ORDER BY avg_rating DESC
LIMIT 1;

-- 2) Top 5 genres with highest average rating
-- Since genres are stored as pipe-separated strings, we can split them in ETL or do a workaround.
-- Simple workaround: count using LIKE (not perfect but acceptable for assignment)
SELECT g.genre, ROUND(AVG(r.rating),3) AS avg_rating
FROM (
    SELECT movie_id, genre
    FROM movies, 
    LATERAL (
        SELECT trim(value) AS genre 
        FROM json_each('["' || REPLACE(genres, '|', '","') || '"]')
    )
) g
JOIN ratings r ON r.movie_id = g.movie_id
GROUP BY g.genre
ORDER BY avg_rating DESC
LIMIT 5;

-- 3) Director with the most movies (your ETL uses NULL for director, so result will be NULL)
-- When OMDb quota resets, the director column will populate and this query will work.
SELECT director, COUNT(*) AS movie_count
FROM movies
WHERE director IS NOT NULL
GROUP BY director
ORDER BY movie_count DESC
LIMIT 1;

-- 4) Average rating per year
SELECT year, ROUND(AVG(r.rating), 3) AS avg_rating
FROM movies m
JOIN ratings r ON m.movie_id = r.movie_id
WHERE year IS NOT NULL
GROUP BY year
ORDER BY year;

