USE zippto_db;

-- 1. Validate total fixed cost and empty store-nights

WITH RECURSIVE nights AS (
    SELECT DATE('2026-09-28') AS night_date
    UNION ALL
    SELECT night_date + INTERVAL 1 DAY
    FROM nights
    WHERE night_date < '2026-11-22'
),
store_nights AS (
    SELECT s.store_id, n.night_date
    FROM stores s
    CROSS JOIN nights n
    WHERE s.night_enabled = 1
),
night_orders AS (
    SELECT store_id, order_date,
           COUNT(*) AS total_orders
    FROM cleaned_orders
    WHERE since_launch = 1
      AND hour_band = 'Night'
    GROUP BY store_id, order_date
)
SELECT
    COUNT(*) AS total_store_nights,
    SUM(CASE WHEN COALESCE(o.total_orders, 0) = 0
        THEN 1 ELSE 0 END) AS empty_store_nights,
    COUNT(*) * 2300 AS total_fixed_cost
FROM store_nights s
LEFT JOIN night_orders o
    ON s.store_id = o.store_id
    AND s.night_date = o.order_date;


-- 2. Validate experiment group fixed costs

WITH night_orders AS (
    SELECT
        o.order_id,
        o.store_id,
        o.order_date,
        o.customer_id,
        COUNT(*) OVER (
            PARTITION BY o.store_id, o.order_date
        ) AS store_night_orders
    FROM cleaned_orders o
    JOIN stores s
        ON o.store_id = s.store_id
    WHERE o.since_launch = 1
      AND o.hour_band = 'Night'
      AND s.night_enabled = 1
)
SELECT
    e.experiment_group,
    COUNT(*) AS total_orders,
    ROUND(SUM(2300.0 / n.store_night_orders), 0)
        AS fixed_cost
FROM night_orders n
LEFT JOIN experiment_assignment e
    ON n.customer_id = e.customer_id
GROUP BY e.experiment_group;