-- sql/retention_analysis.sql

WITH user_cohorts AS (
    -- Get the first session/event for each user to define their cohort
    SELECT 
        user_id,
        MIN(DATE_TRUNC('day', event_time)) AS cohort_date
    FROM processed_events
    GROUP BY user_id
),
retention_data AS (
    -- Calculate days since first event for every subsequent event
    SELECT 
        e.user_id,
        c.cohort_date,
        DATE_TRUNC('day', e.event_time) AS event_date,
        EXTRACT(DAY FROM e.event_time - c.cohort_date) as days_since_signup
    FROM processed_events e
    JOIN user_cohorts c ON e.user_id = c.user_id
)
SELECT 
    cohort_date,
    COUNT(DISTINCT user_id) as cohort_size,
    
    -- Day 1 Retention (Users returning exactly 1 day after cohort_date)
    COUNT(DISTINCT CASE WHEN days_since_signup = 1 THEN user_id END) AS day_1_retained,
    ROUND(COUNT(DISTINCT CASE WHEN days_since_signup = 1 THEN user_id END) * 100.0 / COUNT(DISTINCT user_id), 2) AS day_1_retention_rate,
    
    -- Day 7 Retention
    COUNT(DISTINCT CASE WHEN days_since_signup = 7 THEN user_id END) AS day_7_retained,
    ROUND(COUNT(DISTINCT CASE WHEN days_since_signup = 7 THEN user_id END) * 100.0 / COUNT(DISTINCT user_id), 2) AS day_7_retention_rate
FROM retention_data
GROUP BY cohort_date
ORDER BY cohort_date;
