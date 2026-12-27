USE zippto_db;

WITH night_orders AS (
    SELECT
        o.*,
        s.night_enabled,
        COUNT(*) OVER (
            PARTITION BY o.store_id, o.order_date
        ) AS store_night_orders
    FROM cleaned_orders o
    JOIN stores s
        ON o.store_id = s.store_id
    WHERE o.since_launch = 1
      AND o.hour_band = 'Night'
),
profitability AS (
    SELECT
        e.experiment_group,
        n.order_id,
        0.22 * (n.gmv - n.discount)
            + n.delivery_fee AS net_revenue,
        c.rider_cost_per_order AS rider_cost,
        7 AS packaging_cost,
        CASE
            WHEN n.night_enabled = 1
            THEN 2300.0 / n.store_night_orders
            ELSE 0
        END AS fixed_cost
    FROM night_orders n
    JOIN experiment_assignment e
        ON n.customer_id = e.customer_id
    JOIN cost_rider_by_hour c
        ON n.hour = c.hour
)
SELECT
    experiment_group,
    COUNT(*) AS total_orders,
    ROUND(SUM(net_revenue), 2) AS total_net_revenue,
    ROUND(SUM(rider_cost), 2) AS total_rider_cost,
    ROUND(SUM(packaging_cost), 2) AS total_packaging_cost,
    ROUND(SUM(fixed_cost), 2) AS total_fixed_cost,
    ROUND(SUM(
        net_revenue - rider_cost
        - packaging_cost - fixed_cost
    ), 2) AS total_contribution_margin,
    ROUND(AVG(
        net_revenue - rider_cost
        - packaging_cost - fixed_cost
    ), 2) AS margin_per_order
FROM profitability
GROUP BY experiment_group;