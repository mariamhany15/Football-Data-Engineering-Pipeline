-- Check negative home scores
SELECT *
FROM silver.matches
WHERE home_score_full_time < 0;


-- Check negative away scores
SELECT *
FROM silver.matches
WHERE away_score_full_time < 0;


-- Check finished matches with missing scores
SELECT *
FROM silver.matches
WHERE status = 'FINISHED'
  AND (
      home_score_full_time IS NULL
      OR away_score_full_time IS NULL
  );