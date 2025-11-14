# run_query.py
import sqlite3
DB = "ecom.db"
conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
c = conn.cursor()

query = """
SELECT
    c.name AS customer_name,
    p.name AS product_name,
    oi.quantity AS quantity,
    p.price AS price,
    pay.amount AS amount,
    pay.status AS payment_status,
    o.order_date AS order_date
FROM order_items oi
JOIN orders o ON oi.order_id = o.id
JOIN customers c ON o.customer_id = c.id
JOIN products p ON oi.product_id = p.id
LEFT JOIN payments pay ON pay.order_id = o.id
ORDER BY o.order_date DESC, o.id
LIMIT 20;
"""

for row in c.execute(query):
    print(dict(row))

conn.close()
