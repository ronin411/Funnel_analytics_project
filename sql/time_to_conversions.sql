SELECT
    u.source,
    u.device,

    COUNT(*) AS purchasers,

    ROUND(
        AVG(
            EXTRACT(EPOCH FROM (e.event_time - u.signup_time)) / 60
        )::numeric,
        2
    ) AS avg_minutes_to_convert,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (
            ORDER BY EXTRACT(EPOCH FROM (e.event_time - u.signup_time)) / 60
        )::numeric,
        2
    ) AS median_minutes_to_convert

FROM users u
JOIN events e
    ON u.user_id = e.user_id

WHERE e.event_name = 'purchase'

GROUP BY u.source, u.device

ORDER BY median_minutes_to_convert;


