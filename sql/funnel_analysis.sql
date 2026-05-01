-- sql/funnel_analysis.sql

WITH user_events AS (
    SELECT 
        user_id,
        MIN(CASE WHEN event_type = 'view' THEN event_time END) AS first_view,
        MIN(CASE WHEN event_type = 'cart' THEN event_time END) AS first_cart,
        MIN(CASE WHEN event_type = 'purchase' THEN event_time END) AS first_purchase
    FROM processed_events
    GROUP BY user_id
)
SELECT 
    COUNT(CASE WHEN first_view IS NOT NULL THEN 1 END) AS total_views,
    COUNT(CASE WHEN first_cart IS NOT NULL THEN 1 END) AS total_carts,
    COUNT(CASE WHEN first_purchase IS NOT NULL THEN 1 END) AS total_purchases,
    
    -- Conversion Rates
    ROUND(COUNT(CASE WHEN first_cart IS NOT NULL THEN 1 END) * 100.0 / NULLIF(COUNT(CASE WHEN first_view IS NOT NULL THEN 1 END), 0), 2) AS view_to_cart_ratio,
    ROUND(COUNT(CASE WHEN first_purchase IS NOT NULL THEN 1 END) * 100.0 / NULLIF(COUNT(CASE WHEN first_cart IS NOT NULL THEN 1 END), 0), 2) AS cart_to_purchase_ratio,
    ROUND(COUNT(CASE WHEN first_purchase IS NOT NULL THEN 1 END) * 100.0 / NULLIF(COUNT(CASE WHEN first_view IS NOT NULL THEN 1 END), 0), 2) AS overall_conversion_ratio
FROM user_events;
