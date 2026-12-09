SELECT
    match_id,
    COUNT(*) AS occurrences
FROM silver.matches
GROUP BY match_id
HAVING COUNT(*) > 1;