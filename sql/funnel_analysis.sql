WITH funnel AS (
    SELECT
        u.user_id,

        
        MAX(CASE WHEN e.event_name = 'signup' THEN 1 ELSE 0 END)      AS signup,
        MAX(CASE WHEN e.event_name = 'page_view' THEN 1 ELSE 0 END)   AS page_view,
        MAX(CASE WHEN e.event_name = 'add_to_cart' THEN 1 ELSE 0 END) AS add_to_cart,
        MAX(CASE WHEN e.event_name = 'purchase' THEN 1 ELSE 0 END)    AS purchase

    FROM users u
    LEFT JOIN events e
        ON u.user_id = e.user_id
    GROUP BY u.user_id
)

SELECT
    COUNT(*)                           AS total_users,
    SUM(signup)                        AS signup_users,
    SUM(page_view)                     AS page_view_users,
    SUM(add_to_cart)                   AS cart_users,
    SUM(purchase)                      AS purchasers,

    
    ROUND(
        SUM(purchase)::numeric / COUNT(*) * 100,
        2
    ) AS conversion_rate_pct

FROM funnel;


