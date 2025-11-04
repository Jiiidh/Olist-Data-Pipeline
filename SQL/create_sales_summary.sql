-- Create sales summary by customer and region
CREATE TABLE IF NOT EXISTS sales_summary AS
SELECT 
    c.customer_id,
    c.customer_city,
    c.customer_state,
    COUNT(o.order_id) AS total_orders,
    SUM(i.price) AS total_sales,
    AVG(i.price) AS avg_order_value
FROM olist_orders_cleaned o
JOIN olist_customers_dataset c ON o.customer_id = c.customer_id
JOIN olist_order_items_dataset i ON o.order_id = i.order_id
GROUP BY c.customer_id, c.customer_city, c.customer_state
ORDER BY total_sales DESC;
