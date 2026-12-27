--@Q1
SELECT MAX(salary) AS second_highest FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
--@Q2
SELECT d.dept_name, e.name, e.salary
FROM (SELECT *, DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rk FROM employees) e
JOIN departments d ON d.dept_id = e.dept_id WHERE e.rk <= 2;
--@Q3
SELECT email, COUNT(*) AS n FROM contacts GROUP BY email HAVING COUNT(*) > 1;
--@Q4
SELECT contact_id FROM (SELECT contact_id, ROW_NUMBER() OVER (PARTITION BY email ORDER BY contact_id) AS rn FROM contacts) t WHERE rn > 1;
--@Q5
SELECT e.name AS employee, m.name AS manager FROM employees e JOIN employees m ON e.manager_id = m.emp_id WHERE e.salary > m.salary;
--@Q6
SELECT d.dept_name FROM departments d LEFT JOIN employees e ON e.dept_id = d.dept_id WHERE e.emp_id IS NULL;
--@Q7
SELECT c.name FROM customers c LEFT JOIN orders o ON o.customer_id = c.customer_id WHERE o.order_id IS NULL;
--@Q8
SELECT customer_id, order_id, order_date, amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS running_total
FROM orders WHERE status = 'paid';
--@Q9
WITH m AS (SELECT to_char(order_date, 'YYYY-MM') AS month, SUM(amount) AS rev FROM orders WHERE status = 'paid' GROUP BY 1)
SELECT month, rev, LAG(rev) OVER (ORDER BY month) AS prev_rev,
       ROUND(100.0 * (rev - LAG(rev) OVER (ORDER BY month)) / LAG(rev) OVER (ORDER BY month), 1) AS growth_pct
FROM m;
--@Q10
WITH r AS (
  SELECT p.category, p.name, SUM(oi.qty * oi.unit_price) AS rev
  FROM order_items oi JOIN orders o ON o.order_id = oi.order_id JOIN products p ON p.product_id = oi.product_id
  WHERE o.status = 'paid' GROUP BY p.category, p.name),
k AS (SELECT *, RANK() OVER (PARTITION BY category ORDER BY rev DESC) AS rk FROM r)
SELECT category, name, rev, rk FROM k WHERE rk <= 3;
--@Q11
WITH d AS (SELECT DISTINCT user_id, login_date FROM logins),
g AS (SELECT user_id, login_date - (ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY login_date))::int AS grp FROM d)
SELECT user_id, MAX(c) AS longest_streak FROM (SELECT user_id, grp, COUNT(*) AS c FROM g GROUP BY user_id, grp) s GROUP BY user_id;
--@Q12
WITH f AS (SELECT user_id, MIN(login_date) AS first_day FROM logins GROUP BY user_id)
SELECT ROUND(1.0 * COUNT(DISTINCT l.user_id) / (SELECT COUNT(*) FROM f), 2) AS d1_retention
FROM f JOIN logins l ON l.user_id = f.user_id AND l.login_date = f.first_day + 1;
--@Q13
WITH x AS (
  SELECT user_id, event_ts,
         CASE WHEN LAG(event_ts) OVER w IS NULL OR event_ts - LAG(event_ts) OVER w > INTERVAL '30 minutes' THEN 1 ELSE 0 END AS new_s
  FROM events WINDOW w AS (PARTITION BY user_id ORDER BY event_ts)),
s AS (SELECT *, SUM(new_s) OVER (PARTITION BY user_id ORDER BY event_ts) AS sid FROM x)
SELECT user_id, sid AS session_no, MIN(event_ts) AS start_ts, MAX(event_ts) AS end_ts, COUNT(*) AS n_events FROM s GROUP BY user_id, sid;
--@Q14
SELECT c.country,
       SUM(CASE WHEN o.status = 'paid' THEN 1 ELSE 0 END) AS paid,
       SUM(CASE WHEN o.status = 'refunded' THEN 1 ELSE 0 END) AS refunded,
       SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled
FROM orders o JOIN customers c ON c.customer_id = o.customer_id GROUP BY c.country;
--@Q15
WITH r AS (SELECT dept_id, salary, ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary) AS rn, COUNT(*) OVER (PARTITION BY dept_id) AS n FROM employees)
SELECT dept_id, AVG(salary) AS median_salary FROM r WHERE rn IN ((n + 1) / 2, (n + 2) / 2) GROUP BY dept_id;
--@Q16
SELECT customer_id, SUM(amount) AS rev, ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER (), 1) AS pct
FROM orders WHERE status = 'paid' GROUP BY customer_id;
--@Q17
WITH iv AS (SELECT sensor_id, ts AS s, LEAD(ts) OVER (PARTITION BY sensor_id ORDER BY ts) AS e, value FROM readings)
SELECT st.name AS stage, iv.s, iv.e, iv.value
FROM stages st JOIN iv ON iv.sensor_id = st.sensor_id AND iv.s <= st.end_ts AND (iv.e IS NULL OR iv.e >= st.start_ts);
--@Q18
SELECT device, event_id, MAX(value) AS value FROM raw_events GROUP BY device, event_id HAVING COUNT(value) > 0;
--@Q19
WITH RECURSIVE t(emp_id, name, depth, path) AS (
  SELECT emp_id, name, 0, name FROM employees WHERE manager_id IS NULL
  UNION ALL
  SELECT e.emp_id, e.name, t.depth + 1, t.path || ' > ' || e.name FROM employees e JOIN t ON e.manager_id = t.emp_id)
SELECT emp_id, name, depth, path FROM t;
--@Q20
SELECT o.order_id, o.customer_id, o.order_date, p.plan
FROM orders o LEFT JOIN plan_history p
  ON p.customer_id = o.customer_id AND o.order_date >= p.valid_from AND (p.valid_to IS NULL OR o.order_date < p.valid_to);
