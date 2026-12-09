SELECT 'teams' AS table_name, COUNT(*) AS total_rows
FROM silver.teams

UNION ALL

SELECT 'matches', COUNT(*)
FROM silver.matches

UNION ALL

SELECT 'referees', COUNT(*)
FROM silver.referees

UNION ALL

SELECT 'competitions', COUNT(*)
FROM silver.competitions

UNION ALL

SELECT 'seasons', COUNT(*)
FROM silver.seasons

UNION ALL

SELECT 'areas', COUNT(*)
FROM silver.areas

UNION ALL

SELECT 'match_referees', COUNT(*)
FROM silver.match_referees;