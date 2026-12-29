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

--@variant Q21 no_addresses | nobody has an address: everyone is still listed
DELETE FROM addresses;

--@variant Q22 date_gap | a missing date: the next row is not the next day
INSERT INTO weather VALUES (5,'2024-01-10',99);

--@variant Q22 ids_out_of_order | ids do not follow dates
INSERT INTO weather VALUES (0,'2024-01-05',40);

--@variant Q23 earlier_row_last | an earlier login was inserted after the later ones
INSERT INTO activity VALUES (2,1,'2024-01-01',0);

--@variant Q24 exactly_1000 | a bonus of exactly 1000 is not under 1000
UPDATE bonus SET bonus = 1000 WHERE emp_id = 2;

--@variant Q25 none_from_2 | nobody was referred by customer 2
UPDATE referrals SET referee_id = 1 WHERE referee_id = 2;

--@variant Q26 one_winner | one customer is clearly ahead
INSERT INTO orders VALUES (11,4,'2024-05-01',10,'paid'),(12,4,'2024-05-02',10,'paid');

--@variant Q27 exact_limits | countries exactly on each limit
INSERT INTO countries VALUES ('Edge','Asia',3000000,1),('Verge','Asia',1,25000000);

--@variant Q28 repeated_rows | the same student is listed several times in one class
INSERT INTO enrollments VALUES ('A','Art'),('A','Art'),('A','Art');

--@variant Q29 null_seller | a RED deal with no salesperson recorded (breaks NOT IN)
INSERT INTO deals VALUES (9,1,NULL);

--@variant Q30 flat_and_first_long | a flat triangle, and the longest side first
INSERT INTO segments VALUES (1,2,3),(30,10,10);

--@variant Q31 no_single | every number repeats: the answer is one row holding NULL
DELETE FROM numbers WHERE num IN (1,4,5,6);

--@variant Q32 more_rows | more odd and even rows
INSERT INTO movies VALUES (6,'Six','fine',9.9),(7,'Seven','boring',9.0),(9,'Nine','fine',1.0);

--@variant Q33 unknown_sex | a NULL stays NULL
INSERT INTO salaries VALUES (5,'E',NULL,1);

--@variant Q34 second_pair | another pair reaches exactly 3
INSERT INTO credits VALUES (2,1,7);

--@variant Q35 price_changed | the sale price differs from the list price
UPDATE sales SET price = 1234 WHERE sale_id = 2;

--@variant Q36 uneven | an average that does not divide evenly
INSERT INTO project VALUES (3,1),(3,2),(3,3);

--@variant Q37 window_edges | sales on the first and last day of the window, and one the day after
INSERT INTO sales VALUES (8,3,1,'2023-01-01',1,1),(9,3,1,'2023-03-31',1,1),(10,7,1,'2023-04-01',1,1);

--@variant Q38 window_edges | the first day inside the window, the day before it, and a day after the end
INSERT INTO user_actions VALUES (7,7,'2024-06-28','open'),(8,8,'2024-06-27','open'),(9,9,'2024-07-28','open');

--@variant Q39 nobody | no one viewed their own work
DELETE FROM article_views WHERE author_id=viewer_id;

--@variant Q40 new_dept | a department with only a March figure
INSERT INTO dept_revenue VALUES (7,5,'Mar');

--@variant Q41 rating_three | a rating of exactly 3 is not poor
INSERT INTO queries VALUES ('Fish','a',2,3),('Fish','b',3,2);

--@variant Q42 unsold_product | a product that never sold
INSERT INTO price_periods VALUES (3,'2024-01-01','2024-12-31',9);

--@variant Q43 absent_student | a student who never sat anything
INSERT INTO students VALUES (6,'Alex');

--@variant Q44 leap_day_and_old_year | orders on 29 February, and in February of another year
INSERT INTO orders VALUES (11,1,'2024-02-29',1,'paid'),(12,1,'2023-02-10',1,'paid');
INSERT INTO order_items VALUES (11,1,10,5),(12,2,50,10);

--@variant Q45 no_badges | no badges issued yet
DELETE FROM badges;

--@variant Q46 same_name | two different riders called Alice
INSERT INTO riders VALUES (9,'Alice');
INSERT INTO rides VALUES (9,9,5);

--@variant Q47 new_city | another Japanese city
INSERT INTO cities VALUES (99,'Kyoto','JPN',1400000);

--@variant Q48 exactly_limit | a US city with exactly 100000 people is left out
INSERT INTO cities VALUES (99,'Even','USA',100000);

--@variant Q49 twins | two students with the same name and passing marks
INSERT INTO exam_scores VALUES (9,'Julia',99);

--@variant Q50 other_vowels_and_twins | names ending in o and in U, and a repeated name
INSERT INTO exam_scores VALUES (9,'Leo',1),(10,'LU',1),(11,'Amina',2);

--@variant Q51 two_equal_but_impossible | two sides match but it still is not a triangle
INSERT INTO segments VALUES (1,1,5),(9,1,1);

--@variant Q52 one_city | only one city: the difference is 0
DELETE FROM cities WHERE id<>1;

--@variant Q53 round_up | a difference that must round up, not to nearest
DELETE FROM wages;
INSERT INTO wages VALUES (1,10),(2,5),(3,7),(4,8);

--@variant Q54 tie | two people reach the top total
INSERT INTO pay VALUES (9,14,4330);

--@variant Q55 empty_continent | a continent with a country but no city is left out
INSERT INTO nations VALUES ('BRA','Brazil','South America');

--@variant Q56 new_country | another African country with a city
INSERT INTO nations VALUES ('GHA','Ghana','Africa');
INSERT INTO cities VALUES (99,'Accra','GHA',1);

--@variant Q57 only_two_levels | only two different salaries: answer is one NULL row
DELETE FROM employees WHERE salary NOT IN (9000,8500);

--@variant Q57 top_tie | two people share the top salary
INSERT INTO employees VALUES (11,'T',10,1,9000,'2024-01-01');

--@variant Q58 all_equal | every score is the same
UPDATE scores SET score = 1;

--@variant Q59 long_run | a run of five is still listed once
INSERT INTO num_log VALUES (8,7),(9,7),(10,7),(11,7),(12,7);

--@variant Q60 tie_at_top | two people tie for the top of a department
INSERT INTO employees VALUES (11,'Twin',20,3,8500,'2024-03-01');

--@variant Q61 four_only | the boss drops to four reports
DELETE FROM staff WHERE emp_id=6;

--@variant Q62 same_lat_only | same latitude but different longitude is still a unique place
INSERT INTO policies VALUES (5,10,7,10,99);

--@variant Q63 tie | two people tie for most friends
INSERT INTO friend_requests VALUES (1,4,'2024-06-10');

--@variant Q64 lonely_root | a tree with only a root
DELETE FROM tree WHERE id>1;

--@variant Q65 even_count | an even number of seats
INSERT INTO seats VALUES (6,'Kim');

--@variant Q66 repeat_buys | someone bought one product twice and the other never
INSERT INTO bought VALUES (4,5),(4,5);

--@variant Q67 twice_in_first_year | two sales in the same first year
INSERT INTO sales VALUES (8,1,1,'2023-11-11',7,5);

--@variant Q68 month_edges | orders on 31 March and 1 April
INSERT INTO orders VALUES (11,6,'2024-03-31',1,'paid'),(12,5,'2024-04-01',1,'paid');

--@variant Q69 changed_on_the_day | a change exactly on the date counts
INSERT INTO price_changes VALUES (4,77,'2024-08-16');

--@variant Q70 first_is_not_lowest_id | a customer's earliest order has the highest delivery_id
INSERT INTO deliveries VALUES (8,1,'2024-07-01','2024-07-01');

--@variant Q71 all_declined | a month with nothing approved shows 0
INSERT INTO payments VALUES (9,'FR','declined',5,'2024-05-05');

--@variant Q72 exactly_full | the total lands exactly on 1000
UPDATE bus_queue SET weight=400 WHERE person_name='John';
UPDATE bus_queue SET weight=250 WHERE person_name='Alex';
UPDATE bus_queue SET weight=100 WHERE person_name='Marie';

--@variant Q73 busy_day | several visitors on one day
INSERT INTO visits VALUES (2,'2024-01-04',500),(3,'2024-01-04',1);

--@variant Q74 january_star | a movie with a perfect rating outside February
INSERT INTO movie_ratings VALUES (4,3,5,'2024-01-01');

--@variant Q75 many_rounds | a stock traded several times
INSERT INTO trades VALUES ('Leet','Buy',30,5),('Leet','Sell',31,6);

--@variant Q76 boundaries | incomes exactly 20000 and 50000
INSERT INTO accounts VALUES (20,20000),(21,50000);

--@variant Q77 new_user | a user who never asked for a confirmation
INSERT INTO signups VALUES (99);

--@variant Q78 refunds | a negative odd amount is still odd
INSERT INTO ledger VALUES (9,-7,'2024-07-03');

--@variant Q79 dip_then_recover | the lowest score is not the first one
INSERT INTO score_history VALUES (105,'Math',80,'2024-01-01'),(105,'Math',50,'2024-02-01'),(105,'Math',90,'2024-03-01');

--@variant Q80 near_misses | only two Gs, and a stop code in the middle
INSERT INTO dna VALUES (7,'CCGGCCTAACC');

--@variant Q81 paid_without_trial | someone paid straight away: not a conversion
INSERT INTO sub_activity VALUES (9,'2024-02-01','paid',10);

--@variant Q82 repeat_rows | one user's repeat purchases must not inflate a pair
INSERT INTO purchases VALUES (5,2,1),(5,3,1),(5,2,1),(5,2,1);

--@variant Q83 tie_on_units | two categories sell the same units in a season
INSERT INTO sales VALUES (8,1,1,'2024-10-06',1,1);

--@variant Q84 fell_at_the_end | a long rise followed by a drop
INSERT INTO perf_reviews VALUES (5,'2024-01-01',1),(5,'2024-02-01',2),(5,'2024-03-01',3),(5,'2024-04-01',1);

--@variant Q85 negative_first_and_again | an early negative, and a second negative later
INSERT INTO covid_tests VALUES (4,'Dan','2023-12-01','Negative'),(4,'Dan','2024-01-10','Negative'),(4,'Dan','2024-03-01','Negative');

--@variant Q86 july_first | a trip on 1 July belongs to the second half
INSERT INTO fuel_trips VALUES (3,'2024-07-01',300,10);

--@variant Q87 exactly_20 | a week of exactly 20 hours is fine
INSERT INTO meetings VALUES (4,'2024-06-03',20),(4,'2024-06-10',21);

--@variant Q88 two_items_only | an imbalanced store with only two products
INSERT INTO inventory VALUES (5,'A',1,100),(5,'B',9,1);

--@variant Q89 new_person | one more person
INSERT INTO occupations VALUES ('Zed','Singer');

--@variant Q90 first_alphabetically | a new name that sorts to the top
INSERT INTO occupations VALUES ('Aaron','Doctor');

--@variant Q91 duplicate_rows | the staff table holds repeated rows
INSERT INTO company_staff VALUES ('E1','M1','S1','L1','C1');

--@variant Q92 negative | coordinates below zero
INSERT INTO stations VALUES (9,'N',-15.5,-7);

--@variant Q93 negative | coordinates below zero
INSERT INTO stations VALUES (9,'N',-15.5,-7);

--@variant Q94 odd_count | an odd number of stations with an outlier
INSERT INTO stations VALUES (9,'N',500,1);

--@variant Q95 band_edges | marks on the edges of a band
INSERT INTO exam_scores VALUES (9,'E70',70),(10,'E69',69),(11,'E100',100),(12,'E0',0);

--@variant Q96 partial_scores | many high but not full scores
INSERT INTO submissions VALUES (20,5,10,19),(21,5,12,39);

--@variant Q97 evil_is_cheaper | an evil wand undercuts a good one with the same power and age
INSERT INTO wands VALUES (9,45,1,7,1);

--@variant Q98 tie_at_max | two coders tie for the maximum, so both stay
INSERT INTO created_challenges VALUES (20,2),(21,2) ON CONFLICT DO NOTHING;
INSERT INTO created_challenges VALUES (22,2);
DELETE FROM created_challenges WHERE challenge_id=22;
INSERT INTO created_challenges VALUES (23,3);

--@variant Q99 retries | several tries at one challenge
INSERT INTO submissions VALUES (20,4,12,1),(21,4,12,2);

--@variant Q100 month_boundary | a project that crosses into the next month
INSERT INTO work_tasks VALUES (8,'2024-10-31','2024-11-01'),(9,'2024-11-01','2024-11-02');

--@variant Q101 equal_offer | a friend with exactly the same offer does not count
UPDATE packages SET salary=15.20 WHERE id IN (1,2);

--@variant Q102 single_self_pair | one (7,7) row has no partner
INSERT INTO xy_pairs VALUES (7,7);

--@variant Q104 banned_driver_and_late_day | a banned driver, and a trip after the range
INSERT INTO banned VALUES (13);
INSERT INTO taxi_trips VALUES (9,1,10,'completed','2024-10-04');

--@variant Q105 run_of_two_and_exact_100 | a run of only two, and a day with exactly 100
INSERT INTO stadium VALUES (9,'2024-01-10',50),(10,'2024-01-11',100),(11,'2024-01-12',101),(12,'2024-01-13',1),(13,'2024-01-14',100);

--@variant Q106 more_text | several hyphens
INSERT INTO posts VALUES (9,'a-b-c DONE');

--@variant Q107 edge_values | 255 and a lone 0 are valid, 999 is not
INSERT INTO ip_logs VALUES (20,'255.255.255.255'),(21,'0.0.0.0'),(22,'1.1.1.999');

--@variant Q108 deeper | a fourth level
INSERT INTO staff VALUES (9,'Ivy',7,10);

--@variant Q109 one_heavy_user | many items from one user still count as one customer
INSERT INTO purchases VALUES (9,1,1),(9,2,1),(9,4,1),(9,5,1);

--@variant Q110 comeback | a hacker who skipped a day no longer counts as every day
INSERT INTO daily_subs VALUES ('2024-03-04',11,20),('2024-03-05',12,35);

--@variant Q111 only_submits | a contest with submissions but no views still appears
INSERT INTO submit_stats VALUES (31,5);

