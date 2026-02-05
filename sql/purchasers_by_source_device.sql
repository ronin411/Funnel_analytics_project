SELECT
    source,
    device,
    COUNT(DISTINCT user_id) AS purchasers
FROM events
WHERE event_name = 'purchase'
GROUP BY source, device
ORDER BY purchasers DESC;
