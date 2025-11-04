-- Create delivery performance summary
CREATE TABLE IF NOT EXISTS delivery_performance AS
SELECT 
    customer_state,
    COUNT(order_id) AS total_deliveries,
    AVG(EXTRACT(EPOCH FROM (order_delivered_customer_date::timestamp - order_purchase_timestamp::timestamp))/86400) AS avg_delivery_days
FROM olist_orders_cleaned
WHERE order_delivered_customer_date IS NOT NULL
GROUP BY customer_state
ORDER BY avg_delivery_days;
