-- Compare API winner with calculated winner

SELECT
    match_id,
    winner,
    calculated_winner
FROM (
    SELECT
        match_id,
        winner,
        CASE
            WHEN home_score_full_time IS NULL
              OR away_score_full_time IS NULL
                THEN NULL
            WHEN home_score_full_time > away_score_full_time
                THEN 'HOME_TEAM'
            WHEN away_score_full_time > home_score_full_time
                THEN 'AWAY_TEAM'
            ELSE 'DRAW'
        END AS calculated_winner
    FROM silver.matches
) AS results
WHERE winner IS DISTINCT FROM calculated_winner;