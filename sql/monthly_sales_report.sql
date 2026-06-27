-- monthly_sales_report.sql
-- Automated monthly sales report: total revenue, orders, and average order value per month

USE ecommerce_sales;

SELECT
    YEAR(order_date) AS sales_year,
    MONTH(order_date) AS sales_month,
    COUNT(*) AS total_orders,
    SUM(total_amount) AS total_revenue,
    ROUND(AVG(total_amount), 2) AS avg_order_value
FROM orders
GROUP BY YEAR(order_date), MONTH(order_date)
ORDER BY sales_year, sales_month;