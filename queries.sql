-- ============================================================================
-- E-commerce Database SQL Queries
-- ============================================================================

-- Query 1: Total Spent Per Customer
-- This query calculates the total amount spent by each customer by joining
-- customers, orders, and payments tables. It shows customer information
-- along with their total spending across all orders.
SELECT 
    c.customer_id,
    c.name,
    c.email,
    COALESCE(SUM(p.amount), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY c.customer_id, c.name, c.email
ORDER BY total_spent DESC;


-- Query 2: Order Details
-- This query provides detailed information about each order including the
-- customer name, total order value (sum of all items), and the total number
-- of items in each order. It joins orders, customers, and order_items tables.
SELECT 
    o.order_id,
    o.order_date,
    c.name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_order_value,
    SUM(oi.quantity) AS number_of_items
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.order_date, c.name
ORDER BY o.order_date DESC;


-- Query 3: Top Products
-- This query identifies the best-selling products by calculating the total
-- quantity sold and total revenue generated for each product. It joins
-- products and order_items tables to aggregate sales data.
SELECT 
    p.product_id,
    p.name,
    SUM(oi.quantity) AS total_quantity_sold,
    SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_id, p.name
ORDER BY total_quantity_sold DESC;


-- Query 4: Recent Orders with Payment Status
-- This query shows recent orders with customer information, total order amount,
-- and payment status. It joins orders, customers, order_items, and payments
-- tables to provide a comprehensive view of order and payment information.
SELECT 
    o.order_id,
    o.order_date,
    c.name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_amount,
    p.status AS payment_status
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY o.order_id, o.order_date, c.name, p.status
ORDER BY o.order_date DESC;
