-- Seed schema + data for the SQL problems.  Dialect: PostgreSQL 17.
-- run_sql.py re-creates everything from this file at the start of every run, so you can't break it.
DROP TABLE IF EXISTS departments, employees, contacts, customers, orders, products, order_items, logins, events,
                     readings, stages, raw_events, plan_history,
                     people, addresses, weather, activity, staff, bonus, referrals, countries, enrollments, reps, firms, deals, segments, numbers, movies, salaries, credits, sales, project, engineers, user_actions, article_views, dept_revenue, queries, price_periods, units_sold, students, subjects, exams, badges, riders, rides, nations, cities, exam_scores, grades, wages, pay, scores, num_log, policies, friend_requests, tree, seats, product_keys, bought, price_changes, deliveries, payments, bus_queue, visits, raters, movie_ratings, trades, accounts, signups, confirmations, ledger, score_history, dna, sub_activity, purchases, perf_reviews, covid_tests, fuel_trips, meetings, inventory, occupations, companies, company_staff, stations, coders, tasks_coding, submissions, created_challenges, wands, work_tasks, grads, best_friends, packages, xy_pairs, taxi_trips, banned, stadium, posts, ip_logs, daily_subs, contests, contest_colleges, view_stats, submit_stats CASCADE;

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

-- Tables for the interview-list questions (Q21 onwards).
CREATE TABLE people (person_id INT PRIMARY KEY, first_name TEXT, last_name TEXT);
INSERT INTO people VALUES (1,'Ann','Lee'),(2,'Bo','Kim'),(3,'Cy','Diaz');
CREATE TABLE addresses (address_id INT PRIMARY KEY, person_id INT, city TEXT, state TEXT);
INSERT INTO addresses VALUES (1,2,'Austin','TX'),(2,9,'Reno','NV');
CREATE TABLE weather (id INT PRIMARY KEY, record_date DATE, temp INT);
INSERT INTO weather VALUES (1,'2024-01-01',10),(2,'2024-01-02',25),(3,'2024-01-03',20),(4,'2024-01-04',30);
CREATE TABLE activity (player_id INT, device_id INT, event_date DATE, games_played INT);
INSERT INTO activity VALUES (1,2,'2024-03-01',5),(1,2,'2024-03-02',6),(2,3,'2024-06-25',1),(3,1,'2024-03-02',0),(3,4,'2024-07-03',5);
CREATE TABLE staff (emp_id INT PRIMARY KEY, name TEXT, boss_id INT, salary INT);
INSERT INTO staff VALUES (1,'Ava',NULL,9000),(2,'Bix',1,4000),(3,'Cal',1,3000),(4,'Dee',1,3500),(5,'Eli',1,2000),(6,'Flo',1,2500),(7,'Gus',2,1500),(8,'Hal',2,1000);
CREATE TABLE bonus (emp_id INT PRIMARY KEY, bonus INT);
INSERT INTO bonus VALUES (2,500),(3,2000),(7,900);
CREATE TABLE referrals (cust_id INT PRIMARY KEY, name TEXT, referee_id INT);
INSERT INTO referrals VALUES (1,'Will',NULL),(2,'Jane',NULL),(3,'Alex',2),(4,'Bill',NULL),(5,'Zack',1),(6,'Mark',2);
CREATE TABLE countries (name TEXT PRIMARY KEY, continent TEXT, area INT, population INT);
INSERT INTO countries VALUES ('Aland','Europe',5000000,1000000),('Borduria','Europe',20000,30000000),('Cadia','Asia',100000,2000000),('Drusel','Africa',3000000,26000000);
CREATE TABLE enrollments (student TEXT, class TEXT);
INSERT INTO enrollments VALUES ('A','Math'),('B','Math'),('C','Math'),('D','Math'),('E','Math'),('A','Art'),('B','Art'),('C','Bio');
CREATE TABLE reps (sales_id INT PRIMARY KEY, name TEXT);
INSERT INTO reps VALUES (1,'John'),(2,'Amy'),(3,'Mark'),(4,'Pam');
CREATE TABLE firms (com_id INT PRIMARY KEY, name TEXT);
INSERT INTO firms VALUES (1,'RED'),(2,'ORANGE'),(3,'YELLOW');
CREATE TABLE deals (deal_id INT PRIMARY KEY, com_id INT, sales_id INT);
INSERT INTO deals VALUES (1,3,4),(2,1,1),(3,1,4),(4,2,2);
CREATE TABLE segments (x INT, y INT, z INT);
INSERT INTO segments VALUES (13,15,30),(10,20,15),(10,10,10),(10,10,12);
CREATE TABLE numbers (num INT);
INSERT INTO numbers VALUES (8),(8),(3),(3),(1),(4),(5),(6);
CREATE TABLE movies (movie_id INT PRIMARY KEY, title TEXT, description TEXT, rating NUMERIC);
INSERT INTO movies VALUES (1,'War','great',8.9),(2,'Science','fiction',8.5),(3,'Irish','boring',6.2),(4,'Ice','fantacy',8.6),(5,'House','interesting',9.1);
CREATE TABLE salaries (id INT PRIMARY KEY, name TEXT, sex TEXT, salary INT);
INSERT INTO salaries VALUES (1,'A','m',2500),(2,'B','f',1500),(3,'C','m',5500),(4,'D','f',500);
CREATE TABLE credits (actor_id INT, director_id INT, ts INT);
INSERT INTO credits VALUES (1,1,0),(1,1,1),(1,1,2),(1,2,3),(1,2,4),(2,1,5),(2,1,6);
CREATE TABLE sales (sale_id INT PRIMARY KEY, product_id INT, seller_id INT, sale_date DATE, quantity INT, price INT);
INSERT INTO sales VALUES (1,1,1,'2023-01-21',10,5),(2,1,2,'2024-02-17',2,5),(3,2,1,'2023-06-02',1,10),(4,4,3,'2024-07-13',2,50),(5,5,3,'2023-03-09',3,100),(6,5,2,'2023-12-25',1,100),(7,6,2,'2024-10-05',1,300),(20,7,1,'2023-02-10',1,10);
CREATE TABLE project (project_id INT, emp_id INT);
INSERT INTO project VALUES (1,1),(1,2),(1,3),(2,1),(2,4);
CREATE TABLE engineers (emp_id INT PRIMARY KEY, name TEXT, years INT);
INSERT INTO engineers VALUES (1,'K',3),(2,'M',2),(3,'N',2),(4,'O',2);
CREATE TABLE user_actions (user_id INT, session_id INT, activity_date DATE, activity_type TEXT);
INSERT INTO user_actions VALUES (1,1,'2024-07-20','open'),(1,1,'2024-07-20','scroll'),(2,4,'2024-07-20','open'),(2,4,'2024-07-21','send'),(3,2,'2024-07-21','open'),(4,3,'2024-06-25','open');
CREATE TABLE article_views (article_id INT, author_id INT, viewer_id INT, view_date DATE);
INSERT INTO article_views VALUES (1,3,5,'2024-08-01'),(1,3,6,'2024-08-02'),(2,7,7,'2024-08-01'),(2,7,6,'2024-08-02'),(3,4,4,'2024-07-21'),(3,4,4,'2024-07-21');
CREATE TABLE dept_revenue (id INT, revenue INT, month TEXT);
INSERT INTO dept_revenue VALUES (1,8000,'Jan'),(2,9000,'Jan'),(3,10000,'Feb'),(1,7000,'Feb'),(1,6000,'Mar');
CREATE TABLE queries (query_name TEXT, result TEXT, position INT, rating INT);
INSERT INTO queries VALUES ('Dog','Golden',1,5),('Dog','Shepherd',2,5),('Dog','Mule',200,1),('Cat','Shirazi',5,2),('Cat','Siamese',3,3),('Cat','Sphynx',7,4);
CREATE TABLE price_periods (product_id INT, start_date DATE, end_date DATE, price INT);
INSERT INTO price_periods VALUES (1,'2024-02-17','2024-02-28',5),(1,'2024-03-01','2024-03-22',20),(2,'2024-02-01','2024-02-20',15),(2,'2024-02-21','2024-03-31',30);
CREATE TABLE units_sold (product_id INT, purchase_date DATE, units INT);
INSERT INTO units_sold VALUES (1,'2024-02-25',100),(1,'2024-03-01',15),(2,'2024-02-10',200),(2,'2024-03-22',30);
CREATE TABLE students (student_id INT PRIMARY KEY, name TEXT);
INSERT INTO students VALUES (1,'Alice'),(2,'Bob'),(13,'John');
CREATE TABLE subjects (subject_name TEXT PRIMARY KEY);
INSERT INTO subjects VALUES ('Math'),('Physics');
CREATE TABLE exams (student_id INT, subject_name TEXT);
INSERT INTO exams VALUES (1,'Math'),(1,'Math'),(1,'Physics'),(2,'Math'),(13,'Physics');
CREATE TABLE badges (emp_id INT PRIMARY KEY, unique_id INT);
INSERT INTO badges VALUES (2,501),(3,502),(10,503);
CREATE TABLE riders (id INT PRIMARY KEY, name TEXT);
INSERT INTO riders VALUES (1,'Alice'),(2,'Bob'),(3,'Alex'),(4,'Donald');
CREATE TABLE rides (id INT PRIMARY KEY, user_id INT, distance INT);
INSERT INTO rides VALUES (1,1,120),(2,2,317),(3,3,222),(4,1,197);
CREATE TABLE nations (code TEXT PRIMARY KEY, name TEXT, continent TEXT);
INSERT INTO nations VALUES ('JPN','Japan','Asia'),('USA','United States','North America'),('KEN','Kenya','Africa'),('EGY','Egypt','Africa'),('IND','India','Asia');
CREATE TABLE cities (id INT PRIMARY KEY, name TEXT, code TEXT, population INT);
INSERT INTO cities VALUES (1,'Tokyo','JPN',9700000),(2,'Osaka','JPN',2700000),(3,'Scottsdale','USA',202705),(4,'Corona','USA',124966),(5,'Nairobi','KEN',4400000),(6,'Cairo','EGY',9500000),(7,'Pune','IND',3100000),(8,'Davis','USA',60308);
CREATE TABLE exam_scores (id INT PRIMARY KEY, name TEXT, marks INT);
INSERT INTO exam_scores VALUES (1,'Ashley',81),(2,'Samantha',75),(4,'Julia',76),(3,'Belvet',84),(5,'Scarlet',62),(6,'Kristeen',95),(7,'Amina',69);
CREATE TABLE grades (grade INT, min_mark INT, max_mark INT);
INSERT INTO grades VALUES (1,0,9),(2,10,19),(3,20,29),(4,30,39),(5,40,49),(6,50,59),(7,60,69),(8,70,79),(9,80,89),(10,90,100);
CREATE TABLE wages (id INT PRIMARY KEY, salary INT);
INSERT INTO wages VALUES (1,1420),(2,2006),(3,2210),(4,3000);
CREATE TABLE pay (emp_id INT PRIMARY KEY, months INT, salary INT);
INSERT INTO pay VALUES (1,15,1968),(2,1,3443),(3,17,1608),(4,7,1345),(5,14,4330),(6,6,10103);
CREATE TABLE scores (id INT PRIMARY KEY, score NUMERIC);
INSERT INTO scores VALUES (1,3.50),(2,3.65),(3,4.00),(4,3.85),(5,4.00),(6,3.65);
CREATE TABLE num_log (id INT PRIMARY KEY, num INT);
INSERT INTO num_log VALUES (1,1),(2,1),(3,1),(4,2),(5,1),(6,2),(7,2);
CREATE TABLE policies (pid INT PRIMARY KEY, tiv_2015 INT, tiv_2016 INT, lat INT, lon INT);
INSERT INTO policies VALUES (1,10,5,10,10),(2,20,20,20,20),(3,10,30,20,20),(4,10,40,40,40);
CREATE TABLE friend_requests (requester_id INT, accepter_id INT, accept_date DATE);
INSERT INTO friend_requests VALUES (1,2,'2024-06-03'),(1,3,'2024-06-08'),(2,3,'2024-06-08'),(3,4,'2024-06-09');
CREATE TABLE tree (id INT PRIMARY KEY, p_id INT);
INSERT INTO tree VALUES (1,NULL),(2,1),(3,1),(4,2),(5,2);
CREATE TABLE seats (id INT PRIMARY KEY, student TEXT);
INSERT INTO seats VALUES (1,'Abbot'),(2,'Doris'),(3,'Emerson'),(4,'Green'),(5,'Jeames');
CREATE TABLE product_keys (product_key INT PRIMARY KEY);
INSERT INTO product_keys VALUES (5),(6);
CREATE TABLE bought (customer_id INT, product_key INT);
INSERT INTO bought VALUES (1,5),(2,6),(3,5),(3,6),(1,6),(2,6);
CREATE TABLE price_changes (product_id INT, new_price INT, change_date DATE);
INSERT INTO price_changes VALUES (1,20,'2024-08-14'),(2,50,'2024-08-14'),(1,30,'2024-08-15'),(1,35,'2024-08-16'),(2,65,'2024-08-17'),(3,20,'2024-08-18');
CREATE TABLE deliveries (delivery_id INT PRIMARY KEY, customer_id INT, order_date DATE, pref_date DATE);
INSERT INTO deliveries VALUES (1,1,'2024-08-01','2024-08-02'),(2,2,'2024-08-02','2024-08-02'),(3,1,'2024-08-11','2024-08-11'),(4,3,'2024-08-24','2024-08-24'),(5,3,'2024-08-21','2024-08-22'),(6,2,'2024-08-11','2024-08-13'),(7,4,'2024-08-09','2024-08-09');
CREATE TABLE payments (id INT PRIMARY KEY, country TEXT, state TEXT, amount INT, trans_date DATE);
INSERT INTO payments VALUES (1,'US','approved',1000,'2024-12-18'),(2,'US','declined',2000,'2024-12-19'),(3,'US','approved',2000,'2024-01-01'),(4,'DE','approved',2000,'2024-01-07');
CREATE TABLE bus_queue (person_id INT PRIMARY KEY, person_name TEXT, weight INT, turn INT);
INSERT INTO bus_queue VALUES (5,'Alice',250,1),(4,'Bob',175,5),(3,'Alex',350,2),(6,'John',400,3),(1,'Winston',500,6),(2,'Marie',200,4);
CREATE TABLE visits (customer_id INT, visited_on DATE, amount INT);
INSERT INTO visits VALUES (1,'2024-01-01',100),(2,'2024-01-02',110),(3,'2024-01-03',120),(4,'2024-01-04',130),(5,'2024-01-05',110),(6,'2024-01-06',140),(7,'2024-01-07',150),(8,'2024-01-08',80),(9,'2024-01-09',110),(1,'2024-01-10',130),(3,'2024-01-10',150);
CREATE TABLE raters (user_id INT PRIMARY KEY, name TEXT);
INSERT INTO raters VALUES (1,'Daniel'),(2,'Monica'),(3,'Maria');
CREATE TABLE movie_ratings (movie_id INT, user_id INT, rating INT, created_at DATE);
INSERT INTO movie_ratings VALUES (1,1,3,'2024-01-12'),(1,2,4,'2024-02-11'),(1,3,2,'2024-02-12'),(2,1,5,'2024-02-17'),(2,2,2,'2024-02-01'),(3,1,3,'2024-02-22'),(3,2,4,'2024-02-25');
CREATE TABLE trades (stock_name TEXT, operation TEXT, day INT, price INT);
INSERT INTO trades VALUES ('Leet','Buy',1,1000),('Corona','Buy',2,10),('Leet','Sell',5,9000),('Handbags','Buy',17,30000),('Corona','Sell',3,1010),('Corona','Buy',4,1000),('Corona','Sell',5,500),('Handbags','Sell',29,7000);
CREATE TABLE accounts (account_id INT PRIMARY KEY, income INT);
INSERT INTO accounts VALUES (3,108939),(2,12747),(8,87709),(6,91796);
CREATE TABLE signups (user_id INT PRIMARY KEY);
INSERT INTO signups VALUES (2),(3),(6),(7);
CREATE TABLE confirmations (user_id INT, action TEXT);
INSERT INTO confirmations VALUES (3,'timeout'),(3,'timeout'),(7,'confirmed'),(7,'confirmed'),(7,'confirmed'),(2,'confirmed'),(2,'timeout');
CREATE TABLE ledger (id INT PRIMARY KEY, amount INT, entry_date DATE);
INSERT INTO ledger VALUES (1,150,'2024-07-01'),(2,200,'2024-07-01'),(3,75,'2024-07-01'),(4,300,'2024-07-02'),(5,50,'2024-07-02'),(6,120,'2024-07-03');
CREATE TABLE score_history (student_id INT, subject TEXT, score INT, exam_date DATE);
INSERT INTO score_history VALUES (101,'Math',70,'2024-01-15'),(101,'Math',85,'2024-02-15'),(101,'Physics',65,'2024-01-15'),(101,'Physics',60,'2024-02-15'),(102,'Math',80,'2024-01-15'),(102,'Math',85,'2024-02-15'),(103,'Math',90,'2024-01-15'),(104,'Physics',75,'2024-01-15'),(104,'Physics',85,'2024-02-15');
CREATE TABLE dna (sample_id INT PRIMARY KEY, seq TEXT);
INSERT INTO dna VALUES (1,'ATGCTAGCTAGCTAA'),(2,'GGGTCAATCATC'),(3,'ATATATCGTAGCTA'),(4,'ATGGGGTCATCATAA'),(5,'TCAGTCAGTCAG'),(6,'CGCGTAATGC');
CREATE TABLE sub_activity (user_id INT, activity_date DATE, activity_type TEXT, minutes INT);
INSERT INTO sub_activity VALUES (1,'2024-01-01','free_trial',45),(1,'2024-01-02','free_trial',30),(1,'2024-01-10','paid',75),(1,'2024-01-12','paid',90),(2,'2024-01-05','free_trial',60),(2,'2024-01-09','cancelled',0),(3,'2024-01-07','free_trial',20),(3,'2024-01-20','paid',100),(3,'2024-01-22','cancelled',0);
CREATE TABLE purchases (user_id INT, product_id INT, quantity INT);
INSERT INTO purchases VALUES (1,1,2),(1,4,1),(1,5,3),(2,1,1),(2,4,5),(2,6,1),(3,4,1),(3,5,1),(4,1,1),(4,5,2),(4,4,1),(4,4,1);
CREATE TABLE perf_reviews (emp_id INT, review_date DATE, rating INT);
INSERT INTO perf_reviews VALUES (1,'2024-01-15',2),(1,'2024-04-15',3),(1,'2024-07-15',5),(2,'2024-01-01',5),(2,'2024-02-01',2),(2,'2024-03-01',3),(2,'2024-04-01',4),(3,'2024-01-10',3),(3,'2024-02-10',3),(3,'2024-03-10',4),(4,'2024-01-01',4),(4,'2024-02-01',5);
CREATE TABLE covid_tests (patient_id INT, name TEXT, test_date DATE, result TEXT);
INSERT INTO covid_tests VALUES (1,'Alice','2024-01-05','Positive'),(1,'Alice','2024-01-15','Negative'),(2,'Bob','2024-01-01','Positive'),(2,'Bob','2024-01-08','Positive'),(2,'Bob','2024-01-20','Negative'),(3,'Carol','2024-01-02','Negative'),(3,'Carol','2024-01-09','Positive'),(4,'Dan','2024-01-03','Positive');
CREATE TABLE fuel_trips (driver_id INT, trip_date DATE, km INT, liters INT);
INSERT INTO fuel_trips VALUES (1,'2024-02-01',100,10),(1,'2024-03-01',100,10),(1,'2024-08-01',150,10),(2,'2024-01-10',200,10),(2,'2024-09-10',150,10),(3,'2024-04-01',100,10),(4,'2024-07-01',100,10);
CREATE TABLE meetings (emp_id INT, meeting_date DATE, hours INT);
INSERT INTO meetings VALUES (1,'2024-06-03',12),(1,'2024-06-05',10),(1,'2024-06-10',21),(2,'2024-06-03',25),(2,'2024-06-11',20),(3,'2024-06-09',15),(3,'2024-06-10',15),(3,'2024-06-17',22),(3,'2024-06-24',23);
CREATE TABLE inventory (store_id INT, product_name TEXT, quantity INT, price INT);
INSERT INTO inventory VALUES (1,'Laptop',5,999),(1,'Mouse',50,19),(1,'Cable',20,5),(2,'Phone',15,699),(2,'Charger',8,25),(2,'Case',3,15),(3,'TV',2,500),(3,'Remote',9,10),(4,'Desk',1,200),(4,'Chair',30,80),(4,'Lamp',10,30);
CREATE TABLE occupations (name TEXT, occupation TEXT);
INSERT INTO occupations VALUES ('Samantha','Doctor'),('Julia','Actor'),('Maria','Actor'),('Meera','Singer'),('Ashley','Professor'),('Ketty','Professor'),('Christeen','Professor'),('Jane','Actor'),('Jenny','Doctor'),('Priya','Singer');
CREATE TABLE companies (company_code TEXT PRIMARY KEY, founder TEXT);
INSERT INTO companies VALUES ('C1','Monika'),('C2','Samantha');
CREATE TABLE company_staff (employee_code TEXT, manager_code TEXT, senior_code TEXT, lead_code TEXT, company_code TEXT);
INSERT INTO company_staff VALUES ('E1','M1','S1','L1','C1'),('E2','M1','S1','L1','C1'),('E3','M2','S3','L2','C2'),('E4','M3','S3','L2','C2');
CREATE TABLE stations (id INT PRIMARY KEY, city TEXT, lat NUMERIC, lon NUMERIC);
INSERT INTO stations VALUES (1,'A',10,20),(2,'B',40,60),(3,'C',25,30),(4,'D',31,45);
CREATE TABLE coders (hacker_id INT PRIMARY KEY, name TEXT);
INSERT INTO coders VALUES (1,'Rose'),(2,'Angela'),(3,'Frank'),(4,'Patrick'),(5,'Lisa');
CREATE TABLE tasks_coding (challenge_id INT PRIMARY KEY, full_score INT);
INSERT INTO tasks_coding VALUES (10,20),(11,30),(12,40);
CREATE TABLE submissions (submission_id INT PRIMARY KEY, hacker_id INT, challenge_id INT, score INT);
INSERT INTO submissions VALUES (1,1,10,20),(2,1,11,30),(3,2,10,20),(4,2,10,20),(5,3,10,20),(6,3,11,30),(7,3,12,40),(8,4,12,15),(9,4,12,35),(10,5,11,0);
CREATE TABLE created_challenges (challenge_id INT PRIMARY KEY, hacker_id INT);
INSERT INTO created_challenges VALUES (1,1),(2,1),(3,1),(4,2),(5,2),(6,3),(7,3),(8,4);
CREATE TABLE wands (id INT PRIMARY KEY, age INT, coins INT, power INT, is_evil INT);
INSERT INTO wands VALUES (1,45,1000,7,0),(2,45,800,7,0),(3,45,1200,9,0),(4,17,500,5,0),(5,17,900,5,0),(6,99,100,10,1);
CREATE TABLE work_tasks (task_id INT, start_date DATE, end_date DATE);
INSERT INTO work_tasks VALUES (1,'2024-10-01','2024-10-02'),(2,'2024-10-02','2024-10-03'),(3,'2024-10-03','2024-10-04'),(4,'2024-10-13','2024-10-14'),(5,'2024-10-14','2024-10-15'),(6,'2024-10-28','2024-10-29'),(7,'2024-10-30','2024-10-31');
CREATE TABLE grads (id INT PRIMARY KEY, name TEXT);
INSERT INTO grads VALUES (1,'Ashley'),(2,'Sam'),(3,'Julia'),(4,'Scarlet');
CREATE TABLE best_friends (id INT PRIMARY KEY, friend_id INT);
INSERT INTO best_friends VALUES (1,2),(2,3),(3,4),(4,1);
CREATE TABLE packages (id INT PRIMARY KEY, salary NUMERIC);
INSERT INTO packages VALUES (1,15.20),(2,10.06),(3,11.55),(4,12.12);
CREATE TABLE xy_pairs (x INT, y INT);
INSERT INTO xy_pairs VALUES (20,20),(20,20),(20,21),(23,22),(22,23),(21,20),(5,9);
CREATE TABLE taxi_trips (id INT PRIMARY KEY, client_id INT, driver_id INT, status TEXT, request_at DATE);
INSERT INTO taxi_trips VALUES (1,1,10,'completed','2024-10-01'),(2,2,11,'cancelled_by_driver','2024-10-01'),(3,3,12,'completed','2024-10-01'),(4,4,13,'cancelled_by_client','2024-10-01'),(5,1,10,'completed','2024-10-02'),(6,3,12,'completed','2024-10-02'),(7,4,13,'cancelled_by_driver','2024-10-03');
CREATE TABLE banned (user_id INT PRIMARY KEY);
INSERT INTO banned VALUES (2);
CREATE TABLE stadium (id INT PRIMARY KEY, visit_date DATE, people INT);
INSERT INTO stadium VALUES (1,'2024-01-01',10),(2,'2024-01-02',109),(3,'2024-01-03',150),(4,'2024-01-04',99),(5,'2024-01-05',145),(6,'2024-01-06',1455),(7,'2024-01-07',199),(8,'2024-01-09',188);
CREATE TABLE posts (content_id INT PRIMARY KEY, content_text TEXT);
INSERT INTO posts VALUES (1,'hello world of SQL'),(2,'the QUICK-brown fox'),(3,'modern-day DATA engineer');
CREATE TABLE ip_logs (log_id INT PRIMARY KEY, ip TEXT);
INSERT INTO ip_logs VALUES (1,'192.168.1.1'),(2,'256.1.2.3'),(3,'192.168.001.1'),(4,'192.168.1'),(5,'256.1.2.3'),(6,'10.0.0.255'),(7,'1.2.3.4.5'),(8,'192.168.001.1'),(9,'256.1.2.3');
CREATE TABLE daily_subs (submission_date DATE, submission_id INT, hacker_id INT);
INSERT INTO daily_subs VALUES ('2024-03-01',1,20),('2024-03-01',2,35),('2024-03-02',3,20),('2024-03-02',4,35),('2024-03-02',5,35),('2024-03-03',6,35),('2024-03-03',7,79),('2024-03-03',8,79),('2024-03-04',9,79),('2024-03-04',10,35);
CREATE TABLE contests (contest_id INT PRIMARY KEY, owner TEXT);
INSERT INTO contests VALUES (1,'Rose'),(2,'Angela'),(3,'Frank');
CREATE TABLE contest_colleges (college_id INT PRIMARY KEY, contest_id INT);
INSERT INTO contest_colleges VALUES (11,1),(12,1),(21,2),(31,3);
CREATE TABLE view_stats (college_id INT, views INT);
INSERT INTO view_stats VALUES (11,10),(11,5),(12,7),(21,20);
CREATE TABLE submit_stats (college_id INT, submits INT);
INSERT INTO submit_stats VALUES (11,3),(11,4),(12,1),(21,8),(21,2);
