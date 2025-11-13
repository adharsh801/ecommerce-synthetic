import sqlite3

DB = "ecommerce.db"

QUERIES = [
    ("Total spent per customer", """
SELECT c.customer_id, c.name, c.email,
       COALESCE(SUM(p.amount), 0) AS total_spent
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY c.customer_id, c.name, c.email
ORDER BY total_spent DESC;
"""),
    ("Order details (total & items)", """
SELECT o.order_id, o.order_date, c.name AS customer_name,
       SUM(oi.quantity * oi.unit_price) AS total_order_value,
       SUM(oi.quantity) AS number_of_items
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY o.order_id, o.order_date, c.name
ORDER BY o.order_date DESC;
"""),
    ("Top products", """
SELECT p.product_id, p.name,
       SUM(oi.quantity) AS total_quantity_sold,
       SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.product_id
GROUP BY p.product_id, p.name
ORDER BY total_quantity_sold DESC;
"""),
    ("Recent orders with payment status", """
SELECT o.order_id, o.order_date, c.name AS customer_name,
       COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS total_amount,
       MAX(p.status) AS payment_status
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN payments p ON p.order_id = o.order_id
GROUP BY o.order_id, o.order_date, c.name
ORDER BY o.order_date DESC
LIMIT 10;
"""),
]

def print_table(cursor):
    cols = [d[0] for d in cursor.description]
    print("\n" + " | ".join(cols))
    print("-" * (len(" | ".join(cols))))
    for row in cursor.fetchall():
        print(" | ".join([str(x) if x is not None else "NULL" for x in row]))

def main():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    for title, q in QUERIES:
        print(f"\n==== {title} ====")
        cur.execute(q)
        print_table(cur)
    conn.close()

if __name__ == "__main__":
    main()
