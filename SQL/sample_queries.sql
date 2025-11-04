-- View top 10 customers by spending
SELECT customer_id, total_sales
FROM sales_summary
ORDER BY total_sales DESC
LIMIT 10;

-- Average delivery time by state
SELECT customer_state, avg_delivery_days
FROM delivery_performance
ORDER BY avg_delivery_days;

-- Total sales by region
SELECT customer_state, SUM(total_sales) AS region_sales
FROM sales_summary
GROUP BY customer_state
ORDER BY region_sales DESC;
