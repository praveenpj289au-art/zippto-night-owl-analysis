USE zippto_db;

-- Q1: Total cleaned delivered orders

SELECT COUNT(*) AS total_delivered_orders
FROM cleaned_orders;

-- Q2: Corrected Net GMV by City

SELECT o.city,
       ROUND(SUM(o.gmv + COALESCE(r.refund_gmv, 0)), 2)
           AS net_gmv
FROM cleaned_orders o
LEFT JOIN (
    SELECT LEFT(order_id, LENGTH(order_id) - 2)
           AS original_order_id,
           SUM(gmv) AS refund_gmv
    FROM cleaned_refunds
    WHERE RIGHT(order_id, 2) = '-R'
    GROUP BY original_order_id
) r ON o.order_id = r.original_order_id
WHERE o.since_launch = 1
GROUP BY o.city
ORDER BY net_gmv DESC;

-- Q3: Percentage of night orders since launch

SELECT COUNT(*) AS total_orders,
       SUM(CASE WHEN hour_band = 'Night'
           THEN 1 ELSE 0 END) AS night_orders,
       ROUND(
           100.0 * SUM(CASE WHEN hour_band = 'Night'
           THEN 1 ELSE 0 END) / COUNT(*), 2
       ) AS night_order_percentage
FROM cleaned_orders
WHERE since_launch = 1;

-- Q4: Night vs Day Average Order Value

SELECT hour_band,
       COUNT(*) AS total_orders,
       ROUND(SUM(gmv), 2) AS total_gmv,
       ROUND(AVG(gmv), 2) AS average_order_value
FROM cleaned_orders
WHERE since_launch = 1
GROUP BY hour_band;

-- Q5: Night vs Day On-Time Delivery Percentage

SELECT hour_band,
       COUNT(*) AS total_orders,
       SUM(CASE WHEN delivered_minutes <= promised_minutes
           THEN 1 ELSE 0 END) AS on_time_orders,
       ROUND(100.0 * SUM(CASE
           WHEN delivered_minutes <= promised_minutes
           THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS on_time_percentage
FROM cleaned_orders
WHERE since_launch = 1
GROUP BY hour_band;


-- Q6: Night vs Day Contribution Margin Per Order

WITH order_margin AS (
    SELECT o.hour_band,
           COUNT(*) AS total_orders,
           SUM(0.22 * (o.gmv - o.discount)
               + o.delivery_fee) AS net_revenue,
           SUM(r.rider_cost_per_order) AS rider_cost,
           COUNT(*) * 7 AS packaging_cost
    FROM cleaned_orders o
    JOIN cost_rider_by_hour r
        ON o.hour = r.hour
    WHERE o.since_launch = 1
    GROUP BY o.hour_band
),
night_cost AS (
    SELECT COUNT(*) * 56 * 2300 AS store_cost
    FROM stores
    WHERE night_enabled = 1
)
SELECT hour_band,
       total_orders,
       ROUND(net_revenue, 2) AS net_revenue,
       ROUND(rider_cost, 2) AS rider_cost,
       packaging_cost,
       CASE WHEN hour_band = 'Night'
            THEN store_cost ELSE 0
       END AS night_store_cost,
       ROUND(
           (net_revenue - rider_cost - packaging_cost
           - CASE WHEN hour_band = 'Night'
                  THEN store_cost ELSE 0 END)
           / total_orders, 2
       ) AS contribution_margin_per_order
FROM order_margin
CROSS JOIN night_cost;

-- Q7: Night contribution margin by city

WITH city_margin AS (
    SELECT o.city,
           COUNT(*) AS night_orders,
           SUM(0.22 * (o.gmv - o.discount)
               + o.delivery_fee) AS net_revenue,
           SUM(r.rider_cost_per_order) AS rider_cost,
           COUNT(*) * 7 AS packaging_cost
    FROM cleaned_orders o
    JOIN cost_rider_by_hour r
        ON o.hour = r.hour
    WHERE o.since_launch = 1
      AND o.hour_band = 'Night'
    GROUP BY o.city
),
store_cost AS (
    SELECT city,
           COUNT(*) AS night_enabled_stores,
           COUNT(*) * 56 * 2300 AS night_store_cost
    FROM stores
    WHERE night_enabled = 1
    GROUP BY city
)
SELECT c.city,
       c.night_orders,
       COALESCE(s.night_enabled_stores, 0)
           AS night_enabled_stores,
       COALESCE(s.night_store_cost, 0)
           AS night_store_cost,
       ROUND(
           (c.net_revenue - c.rider_cost
           - c.packaging_cost
           - COALESCE(s.night_store_cost, 0))
           / c.night_orders, 2
       ) AS contribution_margin_per_order
FROM city_margin c
LEFT JOIN store_cost s
    ON c.city = s.city
ORDER BY contribution_margin_per_order ASC;

-- Q8: Night Customer Repeat Rate

WITH night_customers AS (
    SELECT customer_id,
           COUNT(*) AS total_orders
    FROM cleaned_orders
    WHERE since_launch = 1
      AND hour_band = 'Night'
    GROUP BY customer_id
)
SELECT COUNT(*) AS total_night_customers,
       SUM(CASE WHEN total_orders >= 2
           THEN 1 ELSE 0 END) AS repeat_customers,
       ROUND(100.0 * SUM(CASE
           WHEN total_orders >= 2
           THEN 1 ELSE 0 END) / COUNT(*), 2)
           AS repeat_rate
FROM night_customers;


-- Q9: Corrected Night vs Day Refund Rate

SELECT o.hour_band,
       ROUND(SUM(o.gmv), 2) AS gross_gmv,
       ROUND(-SUM(COALESCE(r.refund_gmv, 0)), 2)
           AS refunded_gmv,
       ROUND(-100.0 * SUM(COALESCE(r.refund_gmv, 0))
           / NULLIF(SUM(o.gmv), 0), 2) AS refund_rate
FROM cleaned_orders o
LEFT JOIN (
    SELECT LEFT(order_id, LENGTH(order_id) - 2)
           AS original_order_id,
           SUM(gmv) AS refund_gmv
    FROM cleaned_refunds
    WHERE RIGHT(order_id, 2) = '-R'
    GROUP BY original_order_id
) r ON o.order_id = r.original_order_id
WHERE o.since_launch = 1
GROUP BY o.hour_band;

-- Q10: Duplicate order rows removed

SELECT *
FROM cleaning_summary
WHERE LOWER(metric) LIKE '%duplicate%';

-- Q11: Raw UTC Timestamp Count

SELECT *
FROM cleaning_summary
WHERE LOWER(metric) LIKE '%utc%';

--Q12: Night orders per assigned user and percentage lift

USE zippto_db;

-- Q12: A/B Experiment Analysis

WITH user_orders AS (
    SELECT e.customer_id,
           e.experiment_group,
           COUNT(o.order_id) AS night_orders
    FROM experiment_assignment e
    LEFT JOIN cleaned_orders o
        ON e.customer_id = o.customer_id
        AND o.hour_band = 'Night'
        AND o.since_launch = 1
    GROUP BY e.customer_id, e.experiment_group
),
group_metrics AS (
    SELECT experiment_group,
           COUNT(*) AS assigned_users,
           SUM(night_orders) AS total_night_orders,
           AVG(night_orders) AS orders_per_user
    FROM user_orders
    GROUP BY experiment_group
)
SELECT experiment_group,
       assigned_users,
       total_night_orders,
       ROUND(orders_per_user, 4) AS orders_per_user,
       ROUND(100.0 * (
           orders_per_user /
           NULLIF((
               SELECT orders_per_user
               FROM group_metrics
               WHERE experiment_group = 'control'
           ), 0) - 1
       ), 2) AS lift_percentage
FROM group_metrics;