-- top_categories_report.sql
-- Reports total revenue and order volume by product category

USE ecommerce_sales;

SELECT
    p.product_category,
    COUNT(*) AS total_orders,
    SUM(o.total_amount) AS total_revenue,
    ROUND(AVG(o.total_amount), 2) AS avg_order_value
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_category
ORDER BY total_revenue DESC;