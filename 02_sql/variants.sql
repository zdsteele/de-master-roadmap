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

--@variant Q1 all_same | only one distinct salary: one row holding NULL
UPDATE employees SET salary = 5000;

--@variant Q2 one_salary_dept | a new department where everyone earns the same
INSERT INTO employees VALUES (11,'La',40,1,3000,'2024-03-01'),(12,'Lb',40,1,3000,'2024-03-01');

--@variant Q3 new_pair | another email appears twice
INSERT INTO contacts VALUES (7,'c@x.com');

--@variant Q4 many_copies | many copies of one email: all but the lowest id go
INSERT INTO contacts VALUES (7,'c@x.com'),(8,'c@x.com'),(9,'c@x.com');

--@variant Q5 equal_salary | earning the same as the manager is not earning more
UPDATE employees SET salary = 9000 WHERE emp_id IN (2,3);

--@variant Q8 new_orders | later paid orders, one refunded in between
INSERT INTO orders VALUES (11,3,'2024-05-01',40,'paid'),(12,3,'2024-05-02',999,'refunded'),(13,3,'2024-05-03',5,'paid');

--@variant Q8 ids_out_of_order | a higher order_id has an earlier date
INSERT INTO orders VALUES (11,1,'2023-12-01',7,'paid');

--@variant Q8 single_order | a customer with exactly one paid order
INSERT INTO orders VALUES (11,6,'2024-05-01',60,'paid');

--@variant Q9 revenue_drops | a later month earns less (negative growth)
INSERT INTO orders VALUES (11,1,'2024-05-04',20,'paid');

--@variant Q9 unpaid_ignored | refunded and cancelled orders do not count
INSERT INTO orders VALUES (11,1,'2024-02-02',999,'refunded'),(12,2,'2024-03-02',999,'cancelled');

--@variant Q10 tie_in_category | two products tie on revenue
INSERT INTO products VALUES (8,'Eraser','Stationery',1);
INSERT INTO order_items VALUES (1,8,50,1);

--@variant Q10 unpaid_ignored | a huge refunded sale must not count
INSERT INTO orders VALUES (11,1,'2024-05-01',9999,'refunded');
INSERT INTO order_items VALUES (11,7,999,10);

--@variant Q10 small_category | a category with a single product
INSERT INTO products VALUES (8,'Desk','Furniture',80);
INSERT INTO order_items VALUES (1,8,1,80);

--@variant Q11 single_day | a user with one day, repeated
INSERT INTO logins VALUES (5,'2024-05-09'),(5,'2024-05-09'),(5,'2024-05-09');

--@variant Q11 later_streak_longer | the second streak is the longest
INSERT INTO logins VALUES (6,'2024-05-01'),(6,'2024-05-02'),(6,'2024-05-10'),(6,'2024-05-11'),(6,'2024-05-12'),(6,'2024-05-13'),(6,'2024-05-14');

--@variant Q12 duplicate_day_two | a returning user logs in several times that day
INSERT INTO logins VALUES (5,'2024-05-10'),(5,'2024-05-11'),(5,'2024-05-11'),(5,'2024-05-11');

--@variant Q12 nobody_returns | no one comes back the next day
DELETE FROM logins;
INSERT INTO logins VALUES (1,'2024-05-01'),(1,'2024-05-03'),(2,'2024-05-05');

--@variant Q13 unsorted_rows | a new user's events inserted out of time order
INSERT INTO events VALUES (6,'2024-05-01 12:00:00','view'),(6,'2024-05-01 10:00:00','view'),(6,'2024-05-01 10:20:00','view');

--@variant Q13 slow_drip | every gap is small but the session is long
INSERT INTO events VALUES (7,'2024-05-01 09:00:00','view'),(7,'2024-05-01 09:25:00','view'),(7,'2024-05-01 09:50:00','view'),(7,'2024-05-01 10:15:00','view');

--@variant Q14 new_country_orders | a country that had no orders now has one refund
INSERT INTO orders VALUES (11,6,'2024-05-01',10,'refunded');

--@variant Q14 only_cancelled | a country with only cancelled orders
INSERT INTO customers VALUES (7,'Abe','JP','2024-04-01');
INSERT INTO orders VALUES (11,7,'2024-05-01',10,'cancelled'),(12,7,'2024-05-02',10,'cancelled');

--@variant Q14 many_per_status | several orders of each status for one country
INSERT INTO orders VALUES (11,1,'2024-05-01',1,'refunded'),(12,1,'2024-05-02',1,'refunded'),(13,2,'2024-05-03',1,'cancelled');

--@variant Q15 equal_salaries | a department where the middle values are equal
INSERT INTO employees VALUES (11,'E1',40,1,100,'2024-03-01'),(12,'E2',40,1,500,'2024-03-01'),(13,'E3',40,1,500,'2024-03-01'),(14,'E4',40,1,900,'2024-03-01');

--@variant Q15 outlier | one very large salary pulls the average, not the median
INSERT INTO employees VALUES (11,'Big',10,1,1000000,'2024-03-01');

--@variant Q16 new_payer | one more paying customer
INSERT INTO orders VALUES (11,6,'2024-05-01',333,'paid');

--@variant Q16 one_payer | only one customer has paid orders
DELETE FROM orders WHERE customer_id <> 1;

--@variant Q17 stage_before_data | a stage that ends before the first reading matches nothing
INSERT INTO stages VALUES ('S1','Early',-20,-10);

--@variant Q18 all_null_group | one more group that is entirely NULL, and one mostly NULL
INSERT INTO raw_events VALUES ('d9','e1',NULL),('d9','e1',NULL),('d9','e2',NULL),('d9','e2',NULL),('d9','e2',1);

--@variant Q18 larger_later | the maximum is not the first copy
INSERT INTO raw_events VALUES ('d9','e1',1),('d9','e1',9),('d9','e1',4);

--@variant Q19 second_root | a second person with no manager
INSERT INTO employees VALUES (11,'Solo',10,NULL,1000,'2024-03-01'),(12,'Kid',10,11,900,'2024-03-01');

--@variant Q19 new_leaf | one more report under an existing leaf
INSERT INTO employees VALUES (11,'Mo',10,9,1000,'2024-03-01');

--@variant Q20 no_plan | an order from a customer with no plan still appears
INSERT INTO orders VALUES (11,5,'2024-05-01',10,'paid'),(12,6,'2024-05-02',10,'cancelled');

--@variant Q20 long_history | a customer with a third plan
UPDATE plan_history SET valid_to = '2024-05-01' WHERE customer_id = 1 AND plan = 'pro';
INSERT INTO plan_history VALUES (1,'max','2024-05-01',NULL);
INSERT INTO orders VALUES (11,1,'2024-04-30',10,'paid'),(12,1,'2024-05-01',10,'paid');

--@variant Q21 new_person | a person without an address row
INSERT INTO people VALUES (4,'Di','Fox');

--@variant Q21 null_city | an address row whose city is unknown
INSERT INTO addresses VALUES (3,3,NULL,'WA');

--@variant Q22 equal_temp | the same temperature is not warmer
INSERT INTO weather VALUES (5,'2024-01-05',30);

--@variant Q23 one_login | a player with a single login
INSERT INTO activity VALUES (9,1,'2023-12-31',0);

--@variant Q23 same_player_two_devices | an earlier day on another device
INSERT INTO activity VALUES (3,9,'2024-01-15',1);

--@variant Q24 edges | a bonus of 999 counts, 1000 and above do not, zero does
INSERT INTO bonus VALUES (4,999),(5,1000),(6,0);

--@variant Q24 no_bonuses | nobody has a bonus
DELETE FROM bonus;

--@variant Q25 more_referrals | more people referred by 2 and by others
INSERT INTO referrals VALUES (7,'Ann',2),(8,'Ben',3),(9,'Cat',NULL);

--@variant Q25 all_unreferred | nobody was referred at all
UPDATE referrals SET referee_id = NULL;

--@variant Q26 three_way_tie | several customers tie for the most orders
INSERT INTO orders VALUES (11,3,'2024-05-01',1,'cancelled'),(12,4,'2024-05-02',1,'refunded');

--@variant Q26 everyone_once | every customer has one order: all are returned
DELETE FROM orders WHERE order_id NOT IN (1,3,4,6);

--@variant Q27 neither | just under both limits
INSERT INTO countries VALUES ('Small','Asia',2999999,24999999);

--@variant Q27 both | over both limits is listed once
INSERT INTO countries VALUES ('Huge','Asia',9000000,90000000);

--@variant Q28 exactly_five | a class with exactly five students
INSERT INTO enrollments VALUES ('A','Zoo'),('B','Zoo'),('C','Zoo'),('D','Zoo'),('E','Zoo');

--@variant Q28 four_with_repeat | five rows but only four students
INSERT INTO enrollments VALUES ('A','Gym'),('B','Gym'),('C','Gym'),('D','Gym'),('D','Gym');

--@variant Q29 no_red_deals | nobody dealt with RED: everyone is listed
DELETE FROM deals WHERE com_id = 1;

--@variant Q29 no_deals_rep | a salesperson with no deals at all
INSERT INTO reps VALUES (5,'Kai');

--@variant Q30 degenerate | two sides adding exactly to the third
INSERT INTO segments VALUES (1,2,4),(5,5,10),(7,3,4);

--@variant Q30 more_valid | ordinary triangles
INSERT INTO segments VALUES (3,4,5),(100,100,1);

--@variant Q31 bigger_repeats | the largest numbers repeat
INSERT INTO numbers VALUES (99),(99),(50);

--@variant Q31 empty_table | no numbers at all: one row holding NULL
DELETE FROM numbers;

--@variant Q32 even_and_good | even ids are excluded whatever the description
INSERT INTO movies VALUES (8,'Eight','great',10.0),(11,'Eleven','boring',10.0);

--@variant Q32 all_boring | every movie is boring: empty answer
UPDATE movies SET description = 'boring';

--@variant Q33 all_same_sex | everyone is m
UPDATE salaries SET sex = 'm';

--@variant Q33 new_rows | more people
INSERT INTO salaries VALUES (5,'E','f',1),(6,'F','m',2);

--@variant Q34 only_twice | twice is not enough
DELETE FROM credits WHERE ts = 2;

--@variant Q34 many_times | a pair with far more than three
INSERT INTO credits VALUES (3,3,7),(3,3,8),(3,3,9),(3,3,10),(3,3,11);

--@variant Q35 identical_sales | two identical sales are both listed
INSERT INTO sales VALUES (30,1,1,'2023-01-21',10,5);

--@variant Q35 new_year | a sale in another year
INSERT INTO sales VALUES (30,3,1,'2019-05-05',1,9);

--@variant Q36 one_person | a project with a single engineer
INSERT INTO project VALUES (4,4);

--@variant Q36 everyone | a project with everyone on it
INSERT INTO project VALUES (5,1),(5,2),(5,3),(5,4);

--@variant Q37 only_before | a product sold only before the window
INSERT INTO sales VALUES (30,3,1,'2022-12-31',1,1);

--@variant Q37 several_inside | several sales, all inside the window
INSERT INTO sales VALUES (30,3,1,'2023-02-01',1,1),(31,3,1,'2023-02-02',1,1),(32,3,2,'2023-03-31',1,1);

--@variant Q38 busy_user | one user with many actions in a day counts once
INSERT INTO user_actions VALUES (1,9,'2024-07-20','a'),(1,9,'2024-07-20','b'),(5,10,'2024-07-20','open');

--@variant Q38 last_day | activity on the final day of the window
INSERT INTO user_actions VALUES (6,11,'2024-07-27','open'),(7,12,'2024-07-27','end');

--@variant Q39 more_self_views | another author views their own article twice
INSERT INTO article_views VALUES (9,6,6,'2024-08-03'),(9,6,6,'2024-08-04');

--@variant Q39 others_only | plenty of views by other people
INSERT INTO article_views VALUES (9,8,1,'2024-08-03'),(9,8,2,'2024-08-04');

--@variant Q40 march_only_and_full | one department with all three months, one with March only
INSERT INTO dept_revenue VALUES (8,1,'Mar'),(9,1,'Jan'),(9,2,'Feb'),(9,3,'Mar');

--@variant Q40 other_months | April is not a column
INSERT INTO dept_revenue VALUES (1,999,'Apr');

--@variant Q41 all_poor | a query where every result is poor
INSERT INTO queries VALUES ('Owl','a',1,1),('Owl','b',3,2);

--@variant Q41 none_poor | a query with no poor results
INSERT INTO queries VALUES ('Bee','a',1,4),('Bee','b',3,5),('Bee','c',7,3);

--@variant Q42 edge_days | sales on the first and last day of a price period
INSERT INTO units_sold VALUES (1,'2024-02-17',7),(1,'2024-03-22',9),(2,'2024-02-20',11),(2,'2024-02-21',13);

--@variant Q42 unpriced_sale | a sale outside every price period is not counted
INSERT INTO units_sold VALUES (1,'2024-05-01',1000);

--@variant Q43 new_subject | a subject nobody has sat
INSERT INTO subjects VALUES ('Art');

--@variant Q43 no_exams | nobody has sat anything
DELETE FROM exams;

--@variant Q44 exactly_ten | exactly 10 units counts, 9 does not
INSERT INTO products VALUES (8,'Ten','X',1),(9,'Nine','X',1);
INSERT INTO orders VALUES (11,1,'2024-02-01',1,'cancelled');
INSERT INTO order_items VALUES (11,8,4,1),(11,8,6,1),(11,9,9,1);

--@variant Q44 march_ignored | units ordered in March do not count
INSERT INTO orders VALUES (11,1,'2024-03-01',1,'paid'),(12,1,'2024-01-31',1,'paid');
INSERT INTO order_items VALUES (11,1,500,1),(12,2,500,1);

--@variant Q45 new_employee | an employee without a badge
INSERT INTO employees VALUES (11,'New',10,1,1,'2024-03-01');

--@variant Q45 all_badged | everyone has a badge
INSERT INTO badges SELECT emp_id, 900 + emp_id FROM employees WHERE emp_id NOT IN (SELECT emp_id FROM badges);

--@variant Q46 no_rides | nobody has ridden
DELETE FROM rides;

--@variant Q46 many_rides | one rider with many rides, one with none
INSERT INTO rides VALUES (10,2,1),(11,2,2),(12,2,3);
INSERT INTO riders VALUES (10,'Zoe');

--@variant Q47 none | no Japanese cities
DELETE FROM cities WHERE code = 'JPN';

--@variant Q47 small_town | a very small Japanese city
INSERT INTO cities VALUES (98,'Ogi','JPN',1);

--@variant Q48 just_over | 100001 counts
INSERT INTO cities VALUES (98,'Over','USA',100001);

--@variant Q48 big_elsewhere | a large city in another country
INSERT INTO cities VALUES (98,'Big','CAN',5000000);

--@variant Q49 exactly_75 | 75 is not over 75, 76 is
INSERT INTO exam_scores VALUES (9,'At',75),(10,'Above',76);

--@variant Q49 nobody | nobody scores over 75
UPDATE exam_scores SET marks = 10;

--@variant Q50 one_letter | one letter names
INSERT INTO exam_scores VALUES (9,'O',1),(10,'x',1);

--@variant Q50 none | no name ends with a vowel
UPDATE exam_scores SET name = name || 'n';

--@variant Q51 each_kind | one more of every kind
INSERT INTO segments VALUES (4,4,4),(5,5,6),(3,4,5),(2,3,6);

--@variant Q51 flat_isosceles | equal sides that cannot close
INSERT INTO segments VALUES (2,2,4),(9,3,3);

--@variant Q52 all_equal | every city has the same population
UPDATE cities SET population = 500;

--@variant Q52 new_extremes | a larger and a smaller city
INSERT INTO cities VALUES (97,'Mega','JPN',99000000),(98,'Tiny','USA',1);

--@variant Q53 no_zeros | nothing was mistyped: the error is 0
DELETE FROM wages;
INSERT INTO wages VALUES (1,11),(2,22),(3,35);

--@variant Q53 big_zeros | many zeros
INSERT INTO wages VALUES (5,100000),(6,10001);

--@variant Q54 clear_winner | one person far ahead
INSERT INTO pay VALUES (9,100,100000);

--@variant Q54 everyone_tied | all earn the same total
UPDATE pay SET months = 2, salary = 50;

--@variant Q55 new_continent | a continent that appears for the first time
INSERT INTO nations VALUES ('BRA','Brazil','South America');
INSERT INTO cities VALUES (98,'Rio','BRA',6700000),(99,'Lima','BRA',10);

--@variant Q55 one_more_city | another Asian city
INSERT INTO cities VALUES (99,'Kyoto','JPN',1400000);

--@variant Q56 no_africa | no African cities: empty answer
DELETE FROM cities WHERE code IN ('KEN','EGY');

--@variant Q56 two_more | more cities in the same country
INSERT INTO cities VALUES (98,'Mombasa','KEN',1),(99,'Giza','EGY',2);

--@variant Q57 null_salary | a NULL salary is not one of the salaries
INSERT INTO employees VALUES (11,'N',10,1,NULL,'2024-01-01');

--@variant Q58 one_score | a single score
DELETE FROM scores WHERE id > 1;

--@variant Q58 new_top | a new highest score, twice
INSERT INTO scores VALUES (7,9.99),(8,9.99),(9,0);

--@variant Q59 only_pairs | two in a row is not enough
DELETE FROM num_log;
INSERT INTO num_log VALUES (1,1),(2,1),(3,2),(4,2),(5,1),(6,1);

--@variant Q59 two_runs | two different numbers have runs
INSERT INTO num_log VALUES (8,9),(9,9),(10,9),(11,2),(12,2),(13,2);

--@variant Q60 new_department | a department with one person
INSERT INTO employees VALUES (11,'Only',40,1,10,'2024-03-01');

--@variant Q60 all_tied | everyone in Sales earns the same
UPDATE employees SET salary = 100 WHERE dept_id = 30;

--@variant Q61 second_manager | another manager reaches exactly five
INSERT INTO staff VALUES (9,'I',2,1),(10,'J',2,1),(11,'K',2,1);

--@variant Q61 four_reports | four reports is not enough
INSERT INTO staff VALUES (9,'I',2,1),(10,'J',2,1);

--@variant Q62 more_qualifying | two more policies that qualify
INSERT INTO policies VALUES (5,20,7,50,50),(6,20,8,60,60);

--@variant Q62 unique_tiv | an unshared tiv_2015 does not count
INSERT INTO policies VALUES (5,777,500,70,70);

--@variant Q63 new_leader | one person pulls ahead
INSERT INTO friend_requests VALUES (5,1,'2024-06-10'),(6,1,'2024-06-11'),(1,7,'2024-06-12');

--@variant Q63 all_tied | everyone has exactly one friend
DELETE FROM friend_requests;
INSERT INTO friend_requests VALUES (1,2,'2024-06-01'),(3,4,'2024-06-02');

--@variant Q64 chain | a deeper chain
INSERT INTO tree VALUES (6,4),(7,6);

--@variant Q64 two_levels | a root with only leaves
DELETE FROM tree WHERE id > 3;

--@variant Q65 one_seat | a single student stays put
DELETE FROM seats WHERE id > 1;

--@variant Q65 two_seats | two students swap
DELETE FROM seats WHERE id > 2;

--@variant Q66 third_product | one more product to buy
INSERT INTO product_keys VALUES (7);
INSERT INTO bought VALUES (3,7);

--@variant Q66 one_product | only one product exists
DELETE FROM bought WHERE product_key = 6;
DELETE FROM product_keys WHERE product_key = 6;

--@variant Q67 later_years | later years are left out
INSERT INTO sales VALUES (30,2,1,'2025-01-01',1,1),(31,2,1,'2021-01-01',3,3);

--@variant Q67 new_product | a product sold once
INSERT INTO sales VALUES (30,3,1,'2020-02-02',4,4);

--@variant Q68 two_in_march | several March orders of any status
INSERT INTO orders VALUES (11,5,'2024-03-02',1,'cancelled'),(12,5,'2024-03-03',1,'refunded'),(13,5,'2023-03-03',1,'paid');

--@variant Q68 no_march | no orders in March at all
DELETE FROM orders WHERE order_date >= '2024-03-01' AND order_date < '2024-04-01';

--@variant Q69 only_later | a product first changed after the date still costs 10
INSERT INTO price_changes VALUES (8,99,'2024-09-01');

--@variant Q69 many_changes | the latest change before the date wins
INSERT INTO price_changes VALUES (9,5,'2024-01-01'),(9,70,'2024-08-10'),(9,60,'2024-08-01'),(9,80,'2024-08-20');

--@variant Q70 all_immediate | every delivery is wanted the same day
UPDATE deliveries SET pref_date = order_date;

--@variant Q70 none_immediate | no delivery is wanted the same day
UPDATE deliveries SET pref_date = order_date + 1;

--@variant Q71 same_month_two_years | the same month in two years stays separate
INSERT INTO payments VALUES (9,'US','approved',5,'2023-12-01');

--@variant Q71 new_country | a second country in an existing month
INSERT INTO payments VALUES (9,'JP','approved',7,'2024-12-01'),(10,'JP','declined',9,'2024-12-02');

--@variant Q72 everyone_fits | light passengers: the last in line is the answer
UPDATE bus_queue SET weight = 10;

--@variant Q72 only_first | only the first person fits
UPDATE bus_queue SET weight = 900;

--@variant Q73 exactly_seven_days | only seven days of data: one row
DELETE FROM visits WHERE visited_on > '2024-01-07';

--@variant Q73 more_days | two more days
INSERT INTO visits VALUES (1,'2024-01-11',1000),(2,'2024-01-12',1);

--@variant Q74 tie_on_count | two users tie on ratings: first name wins
INSERT INTO raters VALUES (4,'Aaron');
INSERT INTO movie_ratings VALUES (1,4,1,'2024-03-01'),(2,4,1,'2024-03-02'),(3,4,1,'2024-03-03');

--@variant Q74 tie_on_average | two movies tie in February: first title wins
INSERT INTO movies VALUES (10,'Aardvark','x',1.0);
INSERT INTO movie_ratings VALUES (10,3,5,'2024-02-29'),(2,3,5,'2024-03-01');
UPDATE movie_ratings SET rating = 5 WHERE created_at >= '2024-02-01' AND created_at < '2024-03-01';

--@variant Q75 loss | a stock that loses money
INSERT INTO trades VALUES ('Bad','Buy',1,500),('Bad','Sell',2,100);

--@variant Q75 break_even | buy and sell at the same price
INSERT INTO trades VALUES ('Flat','Buy',1,50),('Flat','Sell',2,50);

--@variant Q76 empty | no accounts: three rows of zero
DELETE FROM accounts;

--@variant Q76 all_low | everyone is low
UPDATE accounts SET income = 100;

--@variant Q77 all_confirmed | a user who always confirms and one who never does
INSERT INTO signups VALUES (20),(21);
INSERT INTO confirmations VALUES (20,'confirmed'),(20,'confirmed'),(21,'timeout');

--@variant Q77 one_in_three | a rate that needs rounding
INSERT INTO signups VALUES (22);
INSERT INTO confirmations VALUES (22,'confirmed'),(22,'timeout'),(22,'timeout');

--@variant Q78 only_one_parity | one date with only odd amounts, one with only even
INSERT INTO ledger VALUES (9,3,'2024-07-04'),(10,5,'2024-07-04'),(11,4,'2024-07-05');

--@variant Q78 zero | zero is even
INSERT INTO ledger VALUES (9,0,'2024-07-06');

--@variant Q79 equal_is_not_better | the same score again is not an improvement
INSERT INTO score_history VALUES (106,'Art',50,'2024-01-01'),(106,'Art',50,'2024-02-01');

--@variant Q79 high_then_lower | a high middle score does not matter
INSERT INTO score_history VALUES (107,'Art',50,'2024-01-01'),(107,'Art',99,'2024-02-01'),(107,'Art',40,'2024-03-01');

--@variant Q80 other_stops | each stop code at the end
INSERT INTO dna VALUES (7,'ATGCCTAG'),(8,'CCCTGA'),(9,'GGCGGATG');

--@variant Q80 short | very short sequences
INSERT INTO dna VALUES (7,'ATG'),(8,'GG'),(9,'TAAC');

--@variant Q81 trial_only | a long trial with no payment
INSERT INTO sub_activity VALUES (8,'2024-02-01','free_trial',10),(8,'2024-02-02','free_trial',20),(8,'2024-02-03','cancelled',0);

--@variant Q81 uneven_average | averages that need rounding
INSERT INTO sub_activity VALUES (9,'2024-02-01','free_trial',10),(9,'2024-02-02','free_trial',10),(9,'2024-02-03','free_trial',11),(9,'2024-02-04','paid',1),(9,'2024-02-05','paid',2);

--@variant Q82 third_buyer | a pair reaches three users
INSERT INTO purchases VALUES (5,1,1),(5,6,1),(6,1,1),(6,6,1);

--@variant Q82 two_only | a pair with only two users
INSERT INTO purchases VALUES (5,2,1),(5,3,1),(6,2,1),(6,3,1);

--@variant Q83 december_is_winter | December belongs to Winter
INSERT INTO sales VALUES (30,4,1,'2024-12-25',999,1);

--@variant Q83 name_breaks_tie | equal units and revenue: category name decides
DELETE FROM sales;
INSERT INTO sales VALUES (30,1,1,'2024-07-01',2,50),(31,4,1,'2024-07-02',2,50);

--@variant Q84 not_strict | an equal rating breaks the rise
INSERT INTO perf_reviews VALUES (6,'2024-01-01',2),(6,'2024-02-01',3),(6,'2024-03-01',3);

--@variant Q84 two_reviews | two reviews are not enough
INSERT INTO perf_reviews VALUES (7,'2024-01-01',1),(7,'2024-02-01',5);

--@variant Q85 never_recovers | positive with no later negative
INSERT INTO covid_tests VALUES (5,'Eve','2024-01-01','Positive'),(5,'Eve','2024-02-01','Positive');

--@variant Q85 across_months | recovery across a month and leap day
INSERT INTO covid_tests VALUES (6,'Fay','2024-02-20','Positive'),(6,'Fay','2024-03-05','Negative'),(6,'Fay','2024-03-20','Negative');

--@variant Q86 average_of_ratios | trips of very different lengths
INSERT INTO fuel_trips VALUES (5,'2024-02-01',10,10),(5,'2024-03-01',1000,100),(5,'2024-08-01',10,1),(5,'2024-09-01',800,100);

--@variant Q86 no_change | the same ratio is not better
INSERT INTO fuel_trips VALUES (6,'2024-02-01',100,10),(6,'2024-08-01',200,20);

--@variant Q87 sunday_same_week | Monday and Sunday are in the same week
INSERT INTO meetings VALUES (5,'2024-06-03',11),(5,'2024-06-09',11),(5,'2024-06-10',11),(5,'2024-06-16',11);

--@variant Q87 one_week_only | a single overloaded week is not enough
INSERT INTO meetings VALUES (6,'2024-06-03',40),(6,'2024-06-04',40);

--@variant Q88 equal_stock | the same stock is not less
INSERT INTO inventory VALUES (5,'A',4,100),(5,'B',9,50),(5,'C',4,1);

--@variant Q88 new_match | one more store that qualifies
INSERT INTO inventory VALUES (6,'A',1,100),(6,'B',5,50),(6,'C',8,1);

--@variant Q89 many_new | people in every occupation
INSERT INTO occupations VALUES ('A','Doctor'),('B','Actor'),('C','Professor');

--@variant Q89 one_person | a single row
DELETE FROM occupations WHERE name <> 'Julia';

--@variant Q90 long_column | many more professors than anything else
INSERT INTO occupations VALUES ('P1','Professor'),('P2','Professor'),('P3','Professor');

--@variant Q90 no_singers | a column that is entirely NULL
DELETE FROM occupations WHERE occupation = 'Singer';

--@variant Q91 new_codes | more people in one company
INSERT INTO company_staff VALUES ('E5','M4','S4','L3','C1'),('E6','M4','S4','L3','C1');

--@variant Q91 new_company | one more company
INSERT INTO companies VALUES ('C3','Kai');
INSERT INTO company_staff VALUES ('E9','M9','S9','L9','C3');

--@variant Q92 one_station | a single station: distance 0
DELETE FROM stations WHERE id > 1;

--@variant Q92 decimals | fractional coordinates
INSERT INTO stations VALUES (9,'N',55.12345,77.5);

--@variant Q93 one_station | a single station: distance 0
DELETE FROM stations WHERE id > 1;

--@variant Q93 decimals | fractional coordinates
INSERT INTO stations VALUES (9,'N',55.12345,77.5);

--@variant Q94 one_station | a single station
DELETE FROM stations WHERE id > 1;

--@variant Q94 repeated_values | several equal latitudes
INSERT INTO stations VALUES (9,'N',10,1),(10,'M',10,2),(11,'O',10,3);

--@variant Q95 all_low | nobody reaches grade 8
UPDATE exam_scores SET marks = 50;

--@variant Q95 all_high | everyone reaches grade 8
UPDATE exam_scores SET marks = 95;

--@variant Q96 same_challenge_twice | two full scores on one challenge do not count
INSERT INTO submissions VALUES (20,5,10,20),(21,5,10,20);

--@variant Q96 new_double | one more coder with two full scores
INSERT INTO submissions VALUES (20,4,10,20),(21,4,11,30);

--@variant Q97 new_group | a new power and age
INSERT INTO wands VALUES (9,30,50,3,0),(10,30,40,3,0),(11,30,60,3,0);

--@variant Q97 only_evil_group | a group with only evil wands is left out
INSERT INTO wands VALUES (9,31,50,3,1),(10,31,40,3,1);

--@variant Q98 unique_low | a count that is unique but not the maximum stays
INSERT INTO created_challenges VALUES (20,5),(21,5),(22,5),(23,5),(24,5);

--@variant Q98 all_one | everyone made exactly one: all are the maximum
DELETE FROM created_challenges WHERE challenge_id NOT IN (1,4,6,8);

--@variant Q99 zero_total | only zero scores are left out
INSERT INTO submissions VALUES (20,5,12,0),(21,5,10,0);

--@variant Q99 new_best | a later, better try
INSERT INTO submissions VALUES (20,5,11,25),(21,5,11,5);

--@variant Q100 long_chain | five tasks back to back
INSERT INTO work_tasks VALUES (8,'2024-12-01','2024-12-02'),(9,'2024-12-02','2024-12-03'),(10,'2024-12-03','2024-12-04'),(11,'2024-12-04','2024-12-05'),(12,'2024-12-05','2024-12-06');

--@variant Q100 lone_task | a task with nothing next to it
INSERT INTO work_tasks VALUES (8,'2025-01-15','2025-01-16');

--@variant Q101 nobody | friends never have the higher offer
UPDATE packages SET salary = 10;

--@variant Q101 top_friend | the best offer moves to someone else
UPDATE packages SET salary = 99 WHERE id = 3;

--@variant Q102 repeated | a symmetric pair stored several times is listed once
INSERT INTO xy_pairs VALUES (22,23),(23,22),(20,20);

--@variant Q102 one_way | a pair with no mirror
INSERT INTO xy_pairs VALUES (1,2),(1,2),(30,31);

--@variant Q104 all_cancelled | a day where every trip is cancelled
INSERT INTO taxi_trips VALUES (9,1,10,'cancelled_by_client','2024-10-03'),(10,3,12,'cancelled_by_driver','2024-10-03');

--@variant Q104 banned_client | another banned client
INSERT INTO banned VALUES (3);

--@variant Q104 outside_range | trips before and after the three days
INSERT INTO taxi_trips VALUES (9,1,10,'cancelled_by_driver','2024-09-30'),(10,1,10,'completed','2024-10-04');

--@variant Q105 id_gap | a gap in the ids breaks the run
INSERT INTO stadium VALUES (10,'2024-01-10',500),(11,'2024-01-11',500),(13,'2024-01-12',500),(14,'2024-01-13',500);

--@variant Q105 none | no run long enough
UPDATE stadium SET people = 1 WHERE id % 3 = 0;

--@variant Q106 shouting | all capitals and one word
INSERT INTO posts VALUES (9,'SHOUT IT LOUD'),(10,'x');

--@variant Q106 mixed | mixed case inside hyphenated words
INSERT INTO posts VALUES (9,'rE-ENTRY of dATA-driven teams');

--@variant Q107 leading_zero | a leading zero and too few parts
INSERT INTO ip_logs VALUES (20,'01.2.3.4'),(21,'1.2.3.04'),(22,'1.2'),(23,'10.0.0.0');

--@variant Q108 new_leaf | one more person at the bottom
INSERT INTO staff VALUES (9,'Ivy',8,100);

--@variant Q108 flat | everyone reports to the top
UPDATE staff SET boss_id = 1 WHERE emp_id > 1;

--@variant Q109 third_user | a category pair gains users
INSERT INTO purchases VALUES (5,1,1),(5,6,1),(6,2,1),(6,7,1);

--@variant Q109 one_category | users who only buy stationery
INSERT INTO purchases VALUES (7,1,1),(7,2,1),(7,3,1);

--@variant Q110 extra_day | one more day, two hackers tie for busiest
INSERT INTO daily_subs VALUES ('2024-03-05',11,35),('2024-03-05',12,20);

--@variant Q110 newcomer | a new hacker is very busy on the last day
INSERT INTO daily_subs VALUES ('2024-03-04',11,5),('2024-03-04',12,5),('2024-03-04',13,5);

--@variant Q111 empty_contest | a contest whose colleges have no activity is skipped
INSERT INTO contests VALUES (4,'Zed');
INSERT INTO contest_colleges VALUES (41,4);

--@variant Q111 many_rows | many view and submit rows do not multiply each other
INSERT INTO view_stats VALUES (31,1),(31,2),(31,3);
INSERT INTO submit_stats VALUES (31,4),(31,5),(31,6);

--@variant Q107 all_valid | every address is valid: empty answer
DELETE FROM ip_logs WHERE log_id NOT IN (1,6);
