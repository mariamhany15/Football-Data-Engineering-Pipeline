-- Check missing home teams
SELECT m.match_id, m.home_team_id
FROM silver.matches m
LEFT JOIN silver.teams t
    ON m.home_team_id = t.team_id
WHERE t.team_id IS NULL;


-- Check missing away teams
SELECT m.match_id, m.away_team_id
FROM silver.matches m
LEFT JOIN silver.teams t
    ON m.away_team_id = t.team_id
WHERE t.team_id IS NULL;