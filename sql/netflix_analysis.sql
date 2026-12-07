
-- Netflix Content Analysis
-- Database: netflix_db
-- Table: netflix_titles

-- 1. Movies vs TV Shows
SELECT
    type,
    COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY type
ORDER BY total_titles DESC;


-- 2. Top 10 Content-Producing Countries
SELECT
    TRIM(country_name) AS country,
    COUNT(*) AS total_titles
FROM netflix_titles,
LATERAL unnest(string_to_array(country, ',')) AS country_name
WHERE country IS NOT NULL
  AND country <> 'Unknown'
GROUP BY TRIM(country_name)
ORDER BY total_titles DESC
LIMIT 10;


-- 3. Top 10 Netflix Genres
SELECT
    TRIM(genre_name) AS genre,
    COUNT(*) AS total_titles
FROM netflix_titles,
LATERAL unnest(string_to_array(listed_in, ',')) AS genre_name
WHERE listed_in IS NOT NULL
GROUP BY TRIM(genre_name)
ORDER BY total_titles DESC
LIMIT 10;


-- 4. Content Released Per Year
SELECT
    release_year,
    COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY release_year
ORDER BY release_year;


-- 5. Content Ratings Distribution
SELECT
    rating,
    COUNT(*) AS total_titles
FROM netflix_titles
GROUP BY rating
ORDER BY total_titles DESC;


-- 6. Average Movie Duration
SELECT
    ROUND(
        AVG(
            NULLIF(
                substring(duration FROM '[0-9]+'),
                ''
            )::INTEGER
        ),
        2
    ) AS average_movie_duration_minutes
FROM netflix_titles
WHERE type = 'Movie'
  AND duration ~ '[0-9]+';
