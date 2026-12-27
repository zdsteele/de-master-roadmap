-- Seed schema + data for the 20 SQL problems.  Dialect: PostgreSQL 17.
-- run_sql.py re-creates everything from this file at the start of every run, so you can't break it.
DROP TABLE IF EXISTS departments, employees, contacts, customers, orders, products, order_items, logins, events,
                     readings, stages, raw_events, plan_history CASCADE;

CREATE TABLE departments (dept_id INT PRIMARY KEY, dept_name TEXT);
INSERT INTO departments VALUES (10,'Engineering'),(20,'Data'),(30,'Sales'),(40,'Legal');

CREATE TABLE employees (emp_id INT PRIMARY KEY, name TEXT, dept_id INT, manager_id INT, salary INT, hire_date DATE);
INSERT INTO employees VALUES
 (1,'Aiko',10,NULL,9000,'2019-04-01'),(2,'Ben',10,1,7000,'2020-06-15'),(3,'Chie',20,1,8000,'2020-01-10'),
 (4,'Daichi',20,3,8500,'2021-03-01'),(5,'Emi',20,3,6000,'2022-07-01'),(6,'Fumi',30,1,6500,'2021-09-09'),
 (7,'Goro',30,6,6500,'2023-01-15'),(8,'Hana',30,6,5000,'2023-05-20'),(9,'Ivan',10,2,7000,'2022-11-30'),
 (10,'Jun',20,4,4000,'2024-02-01');

CREATE TABLE contacts (contact_id INT PRIMARY KEY, email TEXT);
INSERT INTO contacts VALUES (1,'a@x.com'),(2,'b@x.com'),(3,'a@x.com'),(4,'c@x.com'),(5,'b@x.com'),(6,'a@x.com');

CREATE TABLE customers (customer_id INT PRIMARY KEY, name TEXT, country TEXT, signup_date DATE);
INSERT INTO customers VALUES (1,'Sato','CA','2024-01-05'),(2,'Tanaka','CA','2024-01-20'),(3,'Smith','US','2024-02-03'),
 (4,'Kim','KR','2024-02-14'),(5,'Lee','KR','2024-03-01'),(6,'Muller','DE','2024-03-10');

CREATE TABLE orders (order_id INT PRIMARY KEY, customer_id INT, order_date DATE, amount INT, status TEXT);
INSERT INTO orders VALUES
 (1,1,'2024-01-10',100,'paid'),(2,1,'2024-02-11',200,'paid'),(3,2,'2024-02-15',150,'paid'),
 (4,3,'2024-02-20',300,'refunded'),(5,1,'2024-03-05',50,'paid'),(6,4,'2024-03-12',400,'paid'),
 (7,2,'2024-03-18',250,'cancelled'),(8,3,'2024-03-25',120,'paid'),(9,4,'2024-04-02',80,'paid'),
 (10,2,'2024-04-10',500,'paid');

CREATE TABLE products (product_id INT PRIMARY KEY, name TEXT, category TEXT, price INT);
INSERT INTO products VALUES (1,'Pen','Stationery',5),(2,'Notebook','Stationery',10),(3,'Stapler','Stationery',10),
 (4,'Mouse','Electronics',50),(5,'Keyboard','Electronics',100),(6,'Monitor','Electronics',300),(7,'Cable','Electronics',10);

CREATE TABLE order_items (order_id INT, product_id INT, qty INT, unit_price INT);
INSERT INTO order_items VALUES
 (1,1,10,5),(1,2,5,10),(2,4,2,50),(2,5,1,100),(3,3,5,10),(3,7,10,10),(4,6,1,300),(5,1,10,5),
 (6,5,2,100),(6,4,4,50),(7,2,5,10),(8,7,12,10),(9,1,16,5),(10,6,1,300),(10,4,4,50);

CREATE TABLE logins (user_id INT, login_date DATE);
INSERT INTO logins VALUES
 (1,'2024-05-01'),(1,'2024-05-02'),(1,'2024-05-03'),(1,'2024-05-05'),(1,'2024-05-06'),(1,'2024-05-06'),
 (2,'2024-05-01'),(2,'2024-05-03'),
 (3,'2024-05-02'),(3,'2024-05-03'),(3,'2024-05-04'),(3,'2024-05-05'),
 (4,'2024-05-04');

CREATE TABLE events (user_id INT, event_ts TIMESTAMP, event_type TEXT);
INSERT INTO events VALUES
 (1,'2024-05-01 09:00:00','view'),(1,'2024-05-01 09:10:00','click'),(1,'2024-05-01 09:25:00','view'),
 (1,'2024-05-01 10:30:00','view'),(1,'2024-05-01 10:35:00','buy'),
 (2,'2024-05-01 08:00:00','view'),(2,'2024-05-01 08:31:00','view'),(2,'2024-05-01 08:50:00','click');

-- zero-order hold: each reading "holds" until the next one arrives
CREATE TABLE readings (sensor_id TEXT, ts INT, value INT);
INSERT INTO readings VALUES ('S1',0,10),('S1',10,20),('S1',25,30),('S1',40,15);
CREATE TABLE stages (sensor_id TEXT, name TEXT, start_ts INT, end_ts INT);
INSERT INTO stages VALUES ('S1','A',5,12),('S1','B',25,25),('S1','C',40,50);

CREATE TABLE raw_events (device TEXT, event_id TEXT, value INT);
INSERT INTO raw_events VALUES ('d1','e1',5),('d1','e1',NULL),('d1','e1',5),('d1','e2',NULL),('d1','e2',NULL),
 ('d2','e1',7),('d2','e1',7),('d2','e3',3),('d2','e3',4);

-- SCD type 2, validity is half-open [valid_from, valid_to)
CREATE TABLE plan_history (customer_id INT, plan TEXT, valid_from DATE, valid_to DATE);
INSERT INTO plan_history VALUES
 (1,'free','2024-01-01','2024-02-01'),(1,'pro','2024-02-01',NULL),
 (2,'basic','2024-01-20','2024-04-01'),(2,'pro','2024-04-01',NULL),
 (3,'basic','2024-02-03',NULL),(4,'pro','2024-02-14',NULL);
