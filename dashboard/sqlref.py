"""The SQL syntax page: the PostgreSQL an interview is likely to use. Every example runs on the practice tables in 02_sql/setup.sql."""
from flask import Blueprint, render_template

import config as C

bp = Blueprint("sqlref", __name__)

# (section, tip, [(what it does, sql)])
SECTIONS = [
    ("Select and filter", "Runs in this order: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT. That is why WHERE cannot use a SELECT alias.", [
        ("Pick columns, rename, sort, limit", "SELECT name, salary * 12 AS yearly\nFROM employees\nORDER BY salary DESC\nLIMIT 3 OFFSET 1;"),
        ("Conditions", "SELECT * FROM orders\nWHERE status IN ('paid', 'refunded')\n  AND amount BETWEEN 100 AND 300\n  AND NOT customer_id = 2;"),
        ("Text patterns (ILIKE ignores case, ~ is a regular expression)", "SELECT name FROM customers WHERE name ILIKE 's%';\nSELECT email FROM contacts WHERE email ~ '^a@';"),
        ("Unique values", "SELECT DISTINCT country FROM customers;"),
        ("Postgres only: first row per group", "SELECT DISTINCT ON (customer_id) customer_id, order_date, amount\nFROM orders\nORDER BY customer_id, order_date DESC;"),
    ]),
    ("NULLs", "NULL means unknown. NULL = NULL is not true, and NOT IN with a NULL in the list returns nothing.", [
        ("Test for NULL", "SELECT * FROM employees WHERE manager_id IS NULL;\nSELECT * FROM employees WHERE manager_id IS DISTINCT FROM 1;   -- includes NULLs"),
        ("Replace NULL, or make one", "SELECT COALESCE(valid_to, DATE '9999-12-31') AS valid_to FROM plan_history;\nSELECT amount / NULLIF(amount - 100, 0) AS safe_divide FROM orders;"),
        ("Where NULLs sort", "SELECT name, manager_id FROM employees ORDER BY manager_id DESC NULLS LAST;"),
    ]),
    ("Group and count", "Every selected column must be grouped or inside an aggregate. WHERE filters rows, HAVING filters groups.", [
        ("Aggregates", "SELECT dept_id, COUNT(*) AS people, AVG(salary)::int AS avg_salary, MIN(salary), MAX(salary), SUM(salary)\nFROM employees\nGROUP BY dept_id\nHAVING COUNT(*) > 2;"),
        ("COUNT(*) vs COUNT(column) vs COUNT(DISTINCT)", "SELECT COUNT(*) AS rows, COUNT(manager_id) AS not_null, COUNT(DISTINCT manager_id) AS managers\nFROM employees;"),
        ("Count only some rows", "SELECT customer_id,\n       COUNT(*) FILTER (WHERE status = 'paid') AS paid,\n       SUM(CASE WHEN status = 'paid' THEN amount ELSE 0 END) AS paid_amount\nFROM orders\nGROUP BY customer_id;"),
        ("Find duplicates", "SELECT email, COUNT(*) FROM contacts GROUP BY email HAVING COUNT(*) > 1;"),
        ("Join text or values into one", "SELECT dept_id, STRING_AGG(name, ', ' ORDER BY name) AS names, ARRAY_AGG(salary) AS salaries\nFROM employees GROUP BY dept_id;"),
        ("Subtotals", "SELECT country, COUNT(*) FROM customers GROUP BY ROLLUP (country);"),
    ]),
    ("Joins", "Decide first which rows must survive. A filter on the right table in WHERE turns a LEFT JOIN into an inner join: put it in ON.", [
        ("Inner and left", "SELECT c.name, o.amount\nFROM customers c\nJOIN orders o ON o.customer_id = c.customer_id;\n\nSELECT c.name, o.amount\nFROM customers c\nLEFT JOIN orders o ON o.customer_id = c.customer_id AND o.status = 'paid';"),
        ("Full and cross", "SELECT d.dept_name, e.name\nFROM departments d FULL JOIN employees e USING (dept_id);\n\nSELECT d.dept_name, p.category\nFROM departments d CROSS JOIN (SELECT DISTINCT category FROM products) p;"),
        ("Self join", "SELECT e.name, m.name AS manager\nFROM employees e\nLEFT JOIN employees m ON m.emp_id = e.manager_id;"),
        ("Rows with no match (anti join)", "SELECT c.name FROM customers c\nWHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);"),
        ("Rows with a match, without duplicating them (semi join)", "SELECT c.name FROM customers c\nWHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);"),
        ("Range join", "SELECT r.sensor_id, r.ts, s.name AS stage\nFROM readings r\nJOIN stages s ON s.sensor_id = r.sensor_id AND r.ts BETWEEN s.start_ts AND s.end_ts;"),
        ("Top rows per row (LATERAL)", "SELECT c.name, last.order_date, last.amount\nFROM customers c\nCROSS JOIN LATERAL (SELECT * FROM orders o WHERE o.customer_id = c.customer_id\n                    ORDER BY order_date DESC LIMIT 2) AS last;"),
    ]),
    ("Subqueries, CTEs and sets", "A CTE (WITH) names a step, so you can read the query top to bottom.", [
        ("CTE", "WITH spend AS (\n  SELECT customer_id, SUM(amount) AS total FROM orders WHERE status = 'paid' GROUP BY customer_id\n)\nSELECT c.name, s.total FROM spend s JOIN customers c USING (customer_id)\nWHERE s.total > (SELECT AVG(total) FROM spend);"),
        ("Recursive CTE (org chart)", "WITH RECURSIVE chain AS (\n  SELECT emp_id, name, 1 AS level FROM employees WHERE manager_id IS NULL\n  UNION ALL\n  SELECT e.emp_id, e.name, c.level + 1 FROM employees e JOIN chain c ON e.manager_id = c.emp_id\n)\nSELECT * FROM chain ORDER BY level, emp_id;"),
        ("Combine results", "SELECT customer_id FROM customers\nEXCEPT\nSELECT customer_id FROM orders;          -- also: UNION (removes duplicates), UNION ALL, INTERSECT"),
    ]),
    ("Window functions", "They calculate across rows but keep every row. You cannot filter on one in WHERE: wrap it in a CTE first.", [
        ("Rank: ties differ", "SELECT name, salary,\n       ROW_NUMBER() OVER w AS row_number,   -- 1 2 3 4\n       RANK()       OVER w AS rank,         -- 1 2 2 4\n       DENSE_RANK() OVER w AS dense_rank    -- 1 2 2 3\nFROM employees\nWINDOW w AS (ORDER BY salary DESC);"),
        ("Top N per group", "WITH ranked AS (\n  SELECT *, DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS r FROM employees\n)\nSELECT dept_id, name, salary FROM ranked WHERE r <= 2;"),
        ("Running total and moving average", "SELECT order_date, amount,\n       SUM(amount) OVER (ORDER BY order_date ROWS UNBOUNDED PRECEDING) AS running,\n       AVG(amount) OVER (ORDER BY order_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS last_3\nFROM orders;"),
        ("Previous and next row", "SELECT user_id, event_ts,\n       event_ts - LAG(event_ts) OVER w AS since_last,\n       LEAD(event_type) OVER w AS next_event\nFROM events\nWINDOW w AS (PARTITION BY user_id ORDER BY event_ts);"),
        ("Share of total, first value, buckets", "SELECT name, price,\n       price * 100.0 / SUM(price) OVER (PARTITION BY category) AS pct,\n       FIRST_VALUE(name) OVER (PARTITION BY category ORDER BY price DESC) AS dearest,\n       NTILE(4) OVER (ORDER BY price) AS quartile\nFROM products;"),
        ("Gaps and islands: streaks of days", "WITH days AS (SELECT DISTINCT user_id, login_date FROM logins),\ng AS (\n  SELECT user_id, login_date,\n         login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp\n  FROM days\n)\nSELECT user_id, MIN(login_date), MAX(login_date), COUNT(*) AS streak\nFROM g GROUP BY user_id, grp ORDER BY user_id;"),
    ]),
    ("Dates", "Postgres date maths differs from MySQL and Spark, so say which dialect you are writing.", [
        ("Parts and truncation", "SELECT DATE_TRUNC('month', order_date)::date AS month, EXTRACT(DOW FROM order_date) AS weekday, TO_CHAR(order_date, 'YYYY-MM') AS ym\nFROM orders;"),
        ("Add and subtract", "SELECT hire_date + 30 AS plus_30_days, hire_date + INTERVAL '1 month' AS next_month, CURRENT_DATE - hire_date AS days_here\nFROM employees;"),
        ("Fill missing days", "SELECT d::date AS day, COUNT(o.order_id)\nFROM generate_series(DATE '2024-03-01', DATE '2024-03-10', INTERVAL '1 day') AS d\nLEFT JOIN orders o ON o.order_date = d::date\nGROUP BY d ORDER BY d;"),
    ]),
    ("Text, numbers and types", "`::type` is Postgres shorthand for CAST.", [
        ("Text", "SELECT UPPER(name), LENGTH(name), SUBSTRING(name FROM 1 FOR 2), name || '!' AS shout, TRIM('  x  '),\n       REPLACE(name, 'a', 'o'), SPLIT_PART('a@x.com', '@', 2) AS domain\nFROM employees;"),
        ("Numbers and casts", "SELECT 7 / 2 AS integer_division, 7 / 2.0 AS decimal_division, ROUND(2.567, 2), CEIL(2.1), FLOOR(2.9),\n       7 % 2 AS remainder, CAST('42' AS INT), '2024-05-01'::date, GREATEST(1, 5), LEAST(1, 5);"),
        ("CASE", "SELECT name, CASE WHEN salary >= 8000 THEN 'high' WHEN salary >= 6000 THEN 'mid' ELSE 'low' END AS band\nFROM employees;"),
        ("JSON", "SELECT '{\"user\": {\"id\": 7}, \"tags\": [\"a\"]}'::jsonb -> 'user' ->> 'id' AS user_id;"),
    ]),
    ("Change data", "Say what happens when it runs twice. Loads in a pipeline should be safe to rerun.", [
        ("Insert, update, delete", "INSERT INTO contacts (contact_id, email) VALUES (7, 'd@x.com') RETURNING *;\nUPDATE orders SET status = 'paid' WHERE order_id = 7;\nDELETE FROM orders WHERE status = 'refunded';"),
        ("Upsert", "INSERT INTO departments VALUES (20, 'Data Platform')\nON CONFLICT (dept_id) DO UPDATE SET dept_name = EXCLUDED.dept_name;"),
        ("MERGE", "MERGE INTO departments d\nUSING (VALUES (30, 'Revenue'), (50, 'Ops')) AS s(dept_id, dept_name)\nON d.dept_id = s.dept_id\nWHEN MATCHED THEN UPDATE SET dept_name = s.dept_name\nWHEN NOT MATCHED THEN INSERT VALUES (s.dept_id, s.dept_name);"),
        ("Delete duplicates, keep one", "DELETE FROM contacts a USING contacts b\nWHERE a.email = b.email AND a.contact_id > b.contact_id;"),
    ]),
    ("Tables, indexes and speed", "For a slow query: look at the plan, then ask whether an index or a smaller input would help.", [
        ("Create and alter", "CREATE TABLE payments (\n  payment_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,\n  order_id INT NOT NULL REFERENCES orders (order_id),\n  amount NUMERIC(12,2) CHECK (amount > 0),\n  paid_at TIMESTAMPTZ DEFAULT now()\n);\nALTER TABLE payments ADD COLUMN method TEXT;"),
        ("Views", "CREATE VIEW paid_orders AS SELECT * FROM orders WHERE status = 'paid';\nCREATE MATERIALIZED VIEW revenue AS SELECT customer_id, SUM(amount) AS total FROM orders GROUP BY 1;\nREFRESH MATERIALIZED VIEW revenue;"),
        ("Indexes and query plans", "CREATE INDEX ON orders (customer_id, order_date);\nEXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 1;"),
        ("Transactions", "-- BEGIN; ...statements...; COMMIT;   (or ROLLBACK; to undo)\nSAVEPOINT before_delete;\nDELETE FROM orders;\nROLLBACK TO SAVEPOINT before_delete;"),
    ]),
]


@bp.get("/sql-syntax")
def page():
    return render_template("sqlref.html", profile=C.PROFILE, sections=SECTIONS)
