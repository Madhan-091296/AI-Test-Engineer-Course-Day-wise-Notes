"""SQL for testers (Day 29): verify the data behind an order flow. Uses SQLite, built into Python.
Run: python sql/db_check.py
"""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE customers (id INTEGER PRIMARY KEY, email TEXT UNIQUE, is_locked INTEGER DEFAULT 0);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, total REAL, status TEXT,
                     created_at TEXT, FOREIGN KEY (customer_id) REFERENCES customers(id));
INSERT INTO customers (email) VALUES ('asha@example.com'), ('ravi@example.com'), ('meera@example.com');
INSERT INTO orders (customer_id, total, status, created_at) VALUES
  (1, 32.39, 'PAID',      '2026-12-01 10:00'),
  (2, 49.66, 'PAID',      '2026-12-01 10:05'),
  (1, 32.39, 'PAID',      '2026-12-01 10:00'),   -- same customer, total and time: duplicate?
  (3,  0.00, 'PAID',      '2026-12-02 09:00'),   -- zero total: bug
  (2, 43.18, 'CANCELLED', '2026-12-03 18:30'),
  (9, 15.99, 'PAID',      '2026-12-04 12:00');   -- customer 9 does not exist: orphan
""")


def check(title, sql):
    rows = db.execute(sql).fetchall()
    print(f"\n{title}\n  {sql.strip()}\n  -> {rows if rows else 'none'}")
    return rows


check("1. Orders by status", "SELECT status, COUNT(*) FROM orders GROUP BY status")
check("2. Invalid totals (zero or negative)", "SELECT id, total FROM orders WHERE total <= 0")
check("3. Possible duplicate orders", """
    SELECT customer_id, total, created_at, COUNT(*) FROM orders
    GROUP BY customer_id, total, created_at HAVING COUNT(*) > 1""")
check("4. Orphan orders (no matching customer)", """
    SELECT o.id, o.customer_id FROM orders o
    LEFT JOIN customers c ON c.id = o.customer_id WHERE c.id IS NULL""")
check("5. Revenue from paid orders", "SELECT ROUND(SUM(total), 2) FROM orders WHERE status = 'PAID'")
check("6. Orders per customer, with email", """
    SELECT c.email, COUNT(o.id) FROM customers c
    LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.email ORDER BY 2 DESC""")
