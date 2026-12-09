SELECT
    'matches' AS table_name,
    COUNT(*) FILTER (WHERE utc_date IS NULL) AS missing_utc_date,
    COUNT(*) FILTER (WHERE home_team_id IS NULL) AS missing_home_team,
    COUNT(*) FILTER (WHERE away_team_id IS NULL) AS missing_away_team,
    COUNT(*) FILTER (WHERE home_score_full_time IS NULL) AS missing_home_score,
    COUNT(*) FILTER (WHERE away_score_full_time IS NULL) AS missing_away_score
FROM silver.matches;