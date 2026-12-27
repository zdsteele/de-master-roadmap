-- 20 most-likely SQL interview problems for data engineering.  Dialect: PostgreSQL 17 (window fns, CTEs, recursive CTEs, interval types).
-- Tables: see setup.sql.   Write your answer under each --@Qn marker (SQL only; lines starting with -- are ignored).
-- Start Postgres once:  docker compose up -d     Grade:  python run_sql.py            (all)    python run_sql.py 7   (one)    python run_sql.py 7 --mine   (see YOUR result table)   python run_sql.py 7 --show   (see the reference result)
-- Result sets are compared ignoring row order and rounding to 2 dp; column NAMES don't matter, column ORDER does.

--@Q1
-- [Easy] Second-highest DISTINCT salary in employees. One row, one column.
-- Follow-up: generalise to Nth. Why does LIMIT 1 OFFSET 1 break on ties?


--@Q2
-- [Easy-Med] For each department return the employees with the top 2 DISTINCT salaries (ties included).
-- Columns: dept_name, name, salary.  (DENSE_RANK vs RANK vs ROW_NUMBER)


--@Q3
-- [Easy] Emails that appear more than once in contacts, with their count. Columns: email, n.


--@Q4
-- [Med] Dedup: return the contact_id values that a "DELETE duplicates, keep the lowest contact_id per email" would remove.
-- (Write it as a SELECT; in a real DELETE you'd wrap it in WHERE contact_id IN (...).)


--@Q5
-- [Easy] Employees who earn strictly more than their manager. Columns: employee, manager.  (self join)


--@Q6
-- [Easy] Departments that have no employees. Column: dept_name.  (anti-join: LEFT JOIN ... IS NULL / NOT EXISTS)


--@Q7
-- [Easy] Customers who have never placed an order. Column: name.


--@Q8
-- [Med] Running total of amount per customer over time, PAID orders only.
-- Columns: customer_id, order_id, order_date, amount, running_total.


--@Q9
-- [Med] Month-over-month revenue (paid orders). Columns: month ('YYYY-MM'), rev, prev_rev, growth_pct (1 dp; NULL for first month).


--@Q10
-- [Med] Top 3 products by revenue (qty*unit_price, PAID orders only) within each category, using RANK (ties share a rank).
-- Columns: category, name, rev, rk.


--@Q11
-- [Hard-ish] Longest run of consecutive login days per user (logins may contain duplicate rows). Columns: user_id, longest_streak.
-- Pattern: gaps and islands (date - row_number is constant within a streak).


--@Q12
-- [Med] Day-1 retention: share of users who logged in on the calendar day after their FIRST login. One row: d1_retention (2 dp).


--@Q13
-- [Hard] Sessionize events: a new session starts when the gap to the user's previous event is > 30 minutes.
-- Columns: user_id, session_no (1-based per user), start_ts, end_ts, n_events.


--@Q14
-- [Med] Pivot: per customer country, count of orders by status. Columns: country, paid, refunded, cancelled.  (conditional aggregation)


--@Q15
-- [Hard] Median salary per department (handle even counts by averaging the middle two). Columns: dept_id, median_salary.


--@Q16
-- [Med] Each customer's share of total PAID revenue as a percentage (1 dp). Columns: customer_id, rev, pct.  (SUM() OVER ())


--@Q17
-- [Hard - zero-order-hold interval join] A reading "holds" until the next reading for that sensor (LEAD(ts)); the last reading holds forever.
-- Return every (stage name, interval start s, interval end e, value) where the reading interval [s, e] overlaps the stage [start_ts, end_ts].
-- Use INCLUSIVE comparisons (<=, >=). Stage B has zero duration - check that it matches. Then flip to < / > and watch B vanish.
-- Columns: stage, s, e, value.  (e is NULL for the open-ended last interval)


--@Q18
-- [Hard - null-safe dedup] raw_events has duplicate rows per (device, event_id), some with NULL value.
-- Return ONE row per (device, event_id) with the MAX non-null value. Drop a group ONLY if every copy is NULL.
-- Columns: device, event_id, value.
-- The buggy version (HAVING COUNT(*) = COUNT(value)) discards the whole group if ANY copy is NULL - which groups does that wrongly lose?


--@Q19
-- [Med] Org chart with a recursive CTE: for every employee give depth (CEO = 0) and path like 'Aiko > Chie > Daichi'.
-- Columns: emp_id, name, depth, path.


--@Q20
-- [Hard - SCD2 as-of join] For each order, which plan was the customer on at order_date? validity is [valid_from, valid_to), NULL valid_to = current.
-- Columns: order_id, customer_id, order_date, plan.


