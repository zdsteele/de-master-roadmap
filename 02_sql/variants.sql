-- Extra datasets: each question is graded on the seed data (setup.sql) AND on every variant listed for it here.
-- A variant is the seed data plus the statements under it (undone after the check, so nothing is ever changed for good).
--   --@variant Q7,Q6 name | what is different, and which wrong answer it catches
-- Only edge cases the question statement settles are listed: a correct answer may never fail on one of these. The reference answer
-- (solutions.sql) is run on the same data, so every case is graded the same way as the seed.

--@variant Q1 top_tie | a second employee earns the top salary (LIMIT 1 OFFSET 1 on plain salary returns the max again)
INSERT INTO employees VALUES (11,'Dup',10,1,9000,'2024-03-01');

--@variant Q1 null_salary | an employee with NULL salary (ORDER BY salary DESC puts NULL first in Postgres)
INSERT INTO employees VALUES (11,'NoPay',10,1,NULL,'2024-03-01');

--@variant Q2 top_tie | two employees share the top salary of Data (RANK would push the next salary out, ROW_NUMBER splits the tie)
INSERT INTO employees VALUES (11,'Twin',20,3,8500,'2024-03-01');

--@variant Q2 three_way_tie | three employees share the top salary of Sales
INSERT INTO employees VALUES (11,'S1',30,6,7000,'2024-03-01'),(12,'S2',30,6,7000,'2024-03-01'),(13,'S3',30,6,7000,'2024-03-01');

--@variant Q3 all_unique | no email appears twice (the answer is an empty table)
DELETE FROM contacts WHERE contact_id IN (3,5,6);

--@variant Q3 many_copies | one email appears four times
INSERT INTO contacts VALUES (7,'d@x.com'),(8,'d@x.com'),(9,'d@x.com'),(10,'d@x.com'),(11,'e@x.com');

--@variant Q4 lowest_id_not_first | the lowest contact_id of an email is not the first row you would guess
INSERT INTO contacts VALUES (0,'a@x.com');

--@variant Q4 all_unique | nothing to delete
DELETE FROM contacts WHERE contact_id IN (3,5,6);

--@variant Q5 more_underpaid_managers | more employees who earn more than their manager
UPDATE employees SET salary = 7500 WHERE emp_id = 8;
UPDATE employees SET salary = 9500 WHERE emp_id = 5;

--@variant Q5 null_manager_salary | a manager with NULL salary (comparisons with NULL are never true)
UPDATE employees SET salary = NULL WHERE emp_id = 3;

--@variant Q6 null_dept_employee | an employee without a department (NOT IN (SELECT dept_id ...) then returns nothing)
INSERT INTO employees VALUES (11,'Zed',NULL,1,5000,'2024-03-01');

--@variant Q6 all_staffed | every department has an employee (empty answer)
INSERT INTO employees VALUES (11,'Lex',40,1,5000,'2024-03-01');

--@variant Q6 more_empty_depts | two more departments, nobody in them
INSERT INTO departments VALUES (50,'Ops'),(60,'HR');

--@variant Q7 null_customer_id | an order with NULL customer_id (NOT IN (SELECT customer_id FROM orders) then returns nothing)
INSERT INTO orders VALUES (11,NULL,'2024-05-01',10,'paid');

--@variant Q7 only_unpaid_orders | customers whose only orders were cancelled or refunded still placed an order
INSERT INTO customers VALUES (7,'Ito','CA','2024-04-01'),(8,'Park','KR','2024-04-02');
INSERT INTO orders VALUES (11,7,'2024-04-15',40,'cancelled'),(12,8,'2024-04-16',60,'refunded');

--@variant Q7 everyone_ordered | every customer has ordered (empty answer; catches hard-coded ids)
INSERT INTO orders VALUES (11,5,'2024-05-01',10,'paid'),(12,6,'2024-05-02',10,'paid');

--@variant Q9 starts_before | an earlier month (December 2023) comes before January 2024
INSERT INTO orders VALUES (11,1,'2023-12-15',100,'paid');

--@variant Q11 month_and_year_boundary | streaks that cross a month end and a year end
INSERT INTO logins VALUES (5,'2024-04-29'),(5,'2024-04-30'),(5,'2024-05-01'),(5,'2024-05-02'),(6,'2023-12-31'),(6,'2024-01-01'),(6,'2024-01-01');

--@variant Q12 consecutive_but_not_after_first | a user with two consecutive days that are not the day after the first login
INSERT INTO logins VALUES (7,'2024-05-20'),(7,'2024-05-22'),(7,'2024-05-23'),(8,'2024-05-20'),(8,'2024-05-21');

--@variant Q13 gap_exactly_30 | a gap of exactly 30 minutes (same session), 31 minutes (new), a session over midnight, a single event
INSERT INTO events VALUES (3,'2024-05-01 08:00:00','view'),(3,'2024-05-01 08:30:00','click'),(3,'2024-05-01 09:01:00','view'),
 (4,'2024-05-01 23:50:00','view'),(4,'2024-05-02 00:10:00','view'),(5,'2024-05-01 12:00:00','view');

--@variant Q15 small_departments | a department of two and a department of one
INSERT INTO employees VALUES (11,'L1',40,1,1000,'2024-03-01'),(12,'L2',40,1,2001,'2024-03-01'),(13,'S1',50,1,777,'2024-03-01');

--@variant Q16 unpaid_only_customer | a customer with only a refunded order must not appear
INSERT INTO orders VALUES (11,6,'2024-05-01',500,'refunded');

--@variant Q17 two_sensors | a second sensor with the same timestamps (the join must match the sensor too)
INSERT INTO readings VALUES ('S2',0,99),('S2',30,98);
INSERT INTO stages VALUES ('S2','D',0,5),('S2','E',28,35);

--@variant Q17 touching | stages that touch an interval only at its first or last moment (inclusive comparisons)
INSERT INTO stages VALUES ('S1','F',10,10),('S1','G',0,0);

--@variant Q18 negative_and_zero | a negative value next to a NULL, a zero next to a NULL, and a lone NULL
INSERT INTO raw_events VALUES ('d5','e1',-5),('d5','e1',NULL),('d6','e1',0),('d6','e1',NULL),('d7','e1',NULL);

--@variant Q19 deeper_chain | two more levels below Jun
INSERT INTO employees VALUES (11,'Kai',20,10,3000,'2024-03-01'),(12,'Lia',20,11,2000,'2024-04-01');

--@variant Q20 boundaries | orders on a valid_from day, on a valid_to day, and before the first plan
INSERT INTO orders VALUES (11,1,'2024-02-01',10,'paid'),(12,2,'2024-04-01',10,'paid'),(13,2,'2024-01-20',10,'paid'),
 (14,3,'2024-01-01',10,'paid'),(15,4,'2024-02-14',10,'paid');
