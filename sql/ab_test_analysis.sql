-- sql/ab_test_analysis.sql

-- Aggregate user events to check mapping for control and variant groups

WITH user_journey AS (
    SELECT 
        user_id,
        experiment_group,
        MAX(CASE WHEN event_type = 'cart' THEN 1 ELSE 0 END) AS reached_cart,
        MAX(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchased
    FROM processed_events
    -- Ensure user was indeed in an experiment group
    WHERE experiment_group IN ('Control', 'Variant')
    GROUP BY user_id, experiment_group
)

SELECT 
    experiment_group,
    COUNT(*) as total_users,
    SUM(reached_cart) as users_reached_cart,
    SUM(purchased) as users_purchased,
    
    -- Conversion rates conditional on reaching cart
    ROUND(SUM(purchased) * 100.0 / NULLIF(SUM(reached_cart), 0), 2) AS cart_to_purchase_conversion_rate,
    ROUND(SUM(purchased) * 100.0 / COUNT(*), 2) AS overall_conversion_rate
FROM user_journey
GROUP BY experiment_group;
