-- SQL interview problems for data engineering.  Dialect: PostgreSQL 17 (window fns, CTEs, recursive CTEs, interval types).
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


--@Q21
-- [Easy] Every person with their city and state, NULL when we have no address. Columns: first_name, last_name, city, state.
-- Tables: people, addresses.
-- (Interview list #1.)


--@Q22
-- [Easy] Ids of days warmer than the day right before (the previous calendar date). Column: id.
-- Tables: weather.
-- (Interview list #6.)


--@Q23
-- [Easy] The first day each player logged in. Columns: player_id, first_login.
-- Tables: activity.
-- (Interview list #7.)


--@Q24
-- [Easy] Staff whose bonus is under 1000, including those with no bonus at all. Columns: name, bonus.
-- Tables: staff, bonus.
-- (Interview list #8.)


--@Q25
-- [Easy] Names of customers who were NOT referred by customer 2 (including those referred by nobody). Column: name.
-- Tables: referrals.
-- (Interview list #9.)


--@Q26
-- [Easy] The customer_id with the most orders (any status). If several tie, return them all. Column: customer_id.
-- Tables: orders.
-- (Interview list #10.)


--@Q27
-- [Easy] Big countries: area of at least 3000000 or population of at least 25000000. Columns: name, population, area.
-- Tables: countries.
-- (Interview list #11.)


--@Q28
-- [Easy] Classes with at least 5 different students. Column: class.
-- Tables: enrollments.
-- (Interview list #12.)


--@Q29
-- [Easy] Salespeople with no deal with the company called RED. Column: name.
-- Tables: reps, firms, deals.
-- (Interview list #13.)


--@Q30
-- [Easy] For each row of three lengths, say whether they make a triangle. Columns: x, y, z, triangle ('Yes' or 'No').
-- Tables: segments.
-- (Interview list #14.)


--@Q31
-- [Easy] The largest number that appears exactly once. NULL if there is none. Column: num.
-- Tables: numbers.
-- (Interview list #15.)


--@Q32
-- [Easy] Movies with an odd movie_id whose description is not 'boring', best rating first. Columns: movie_id, title, rating.
-- Tables: movies.
-- (Interview list #16.)


--@Q33
-- [Easy] Show the table as it would look after swapping every sex value m and f. Columns: id, name, sex, salary.
-- Tables: salaries.
-- (Interview list #17.)


--@Q34
-- [Easy] Actor and director pairs who worked together at least 3 times. Columns: actor_id, director_id.
-- Tables: credits.
-- (Interview list #18.)


--@Q35
-- [Easy] Each sale's product name, year and unit price. Columns: name, year, price.
-- Tables: sales, products.
-- (Interview list #19.)


--@Q36
-- [Easy] Average years of experience on each project, 2 decimals. Columns: project_id, average_years.
-- Tables: project, engineers.
-- (Interview list #20.)


--@Q37
-- [Easy] Products sold ONLY between 2023-01-01 and 2023-03-31 (never outside it). Columns: product_id, name.
-- Tables: sales, products.
-- (Interview list #21.)


--@Q38
-- [Easy] Daily active users for the 30 days ending 2024-07-27 (inclusive). Any action counts. Columns: day, active_users. Days with nobody are left out.
-- Tables: user_actions.
-- (Interview list #22.)


--@Q39
-- [Easy] Authors who viewed at least one of their own articles, each listed once. Column: id.
-- Tables: article_views.
-- (Interview list #23.)


--@Q40
-- [Easy] One row per department id with columns for January, February and March revenue (NULL if none). Columns: id, jan, feb, mar.
-- Tables: dept_revenue.
-- (Interview list #24.)


--@Q41
-- [Easy] Per query_name: quality = average of rating/position, and poor_pct = percent of rows rated under 3. Both 2 decimals. Columns: query_name, quality, poor_pct.
-- Tables: queries.
-- (Interview list #25.)


--@Q42
-- [Easy] Average selling price per product, weighted by units, 2 decimals. A product with no sales gets 0. Columns: product_id, avg_price.
-- Tables: price_periods, units_sold.
-- (Interview list #26.)


--@Q43
-- [Easy] How many times each student sat each subject, including zero. Columns: student_id, name, subject_name, attended.
-- Tables: students, subjects, exams.
-- (Interview list #27.)


--@Q44
-- [Easy] Products with at least 10 units ordered in February 2024 (any status). Columns: name, units.
-- Tables: products, orders, order_items.
-- (Interview list #28.)


--@Q45
-- [Easy] Each employee's name with their badge unique_id, NULL if they have none. Columns: unique_id, name.
-- Tables: employees, badges.
-- (Interview list #29.)


--@Q46
-- [Easy] Total distance for every rider, 0 if they never rode. Two riders can share a name. Columns: name, travelled.
-- Tables: riders, rides.
-- (Interview list #30.)


--@Q47
-- [Easy] All columns of the Japanese cities (country code JPN).
-- Tables: cities.
-- (Interview list #31.)


--@Q48
-- [Easy] All columns of US cities with a population over 100000.
-- Tables: cities.
-- (Interview list #32.)


--@Q49
-- [Easy] Names of students scoring over 75. Column: name.
-- Tables: exam_scores.
-- (Interview list #33.)


--@Q50
-- [Easy] Names that end with a vowel (a, e, i, o or u), each listed once. Column: name.
-- Tables: exam_scores.
-- (Interview list #34.)


--@Q51
-- [Easy] Classify each row: 'Not A Triangle', 'Equilateral', 'Isosceles' or 'Scalene'. Columns: x, y, z, kind.
-- Tables: segments.
-- (Interview list #35.)


--@Q52
-- [Easy] Difference between the largest and smallest city population. Column: difference.
-- Tables: cities.
-- (Interview list #36.)


--@Q53
-- [Easy] Someone's keyboard lost its 0 key, so every zero vanished from salaries they typed. Return real average minus mistyped average, rounded UP to a whole number. Column: error.
-- Tables: wages.
-- (Interview list #37.)


--@Q54
-- [Easy] Total earnings are months * salary. Return the highest total and how many people earn it. Columns: earnings, people.
-- Tables: pay.
-- (Interview list #38.)


--@Q55
-- [Easy] Total city population per continent. Columns: continent, population.
-- Tables: cities, nations.
-- (Interview list #39.)


--@Q56
-- [Easy] Names of all cities in Africa. Column: name.
-- Tables: cities, nations.
-- (Interview list #40.)


--@Q57
-- [Med] The third highest DISTINCT salary. NULL if there is no third. Column: salary.
-- Tables: employees.
-- (Interview list #42.)


--@Q58
-- [Med] Rank the scores, highest = 1. Ties share a rank and no numbers are skipped. Columns: score, rank.
-- Tables: scores.
-- (Interview list #43.)


--@Q59
-- [Med] Numbers that appear at least three rows in a row (rows ordered by id, ids have no gaps). Column: num.
-- Tables: num_log.
-- (Interview list #44.)


--@Q60
-- [Med] The highest paid employee(s) of each department. Columns: dept_name, name, salary.
-- Tables: employees, departments.
-- (Interview list #45.)


--@Q61
-- [Med] Names of managers with at least 5 people reporting directly to them. Column: name.
-- Tables: staff.
-- (Interview list #46.)


--@Q62
-- [Med] Sum tiv_2016 (2 decimals) over policies whose tiv_2015 is shared with another policy AND whose (lat, lon) is unique. Column: total.
-- Tables: policies.
-- (Interview list #48.)


--@Q63
-- [Med] Who has the most friends? Return the id(s) and friend count. Columns: id, friends.
-- Tables: friend_requests.
-- (Interview list #49.)


--@Q64
-- [Med] Label each node 'Root', 'Inner' or 'Leaf'. Columns: id, type.
-- Tables: tree.
-- (Interview list #50.)


--@Q65
-- [Med] Swap each pair of neighbouring seats (1 with 2, 3 with 4 ...). A last odd seat stays. Columns: id, student.
-- Tables: seats.
-- (Interview list #51.)


--@Q66
-- [Med] Customers who bought every product in product_keys. Column: customer_id.
-- Tables: bought, product_keys.
-- (Interview list #52.)


--@Q67
-- [Med] For each product, every sale from the first year it was ever sold. Columns: product_id, first_year, quantity, price.
-- Tables: sales.
-- (Interview list #53.)


--@Q68
-- [Med] For every customer: name, signup_date and how many orders they placed in March 2024 (0 if none). Columns: name, signup_date, march_orders.
-- Tables: customers, orders.
-- (Interview list #54.)


--@Q69
-- [Med] Every product's price on 2024-08-16. Before its first change a product costs 10. Columns: product_id, price.
-- Tables: price_changes.
-- (Interview list #55.)


--@Q70
-- [Med] Of each customer's FIRST order, what percent wanted delivery the same day? 2 decimals. Column: immediate_pct.
-- Tables: deliveries.
-- (Interview list #56.)


--@Q71
-- [Med] Per month and country: number of transactions, number approved, total amount, approved amount. Columns: month (YYYY-MM), country, n, approved_n, amount, approved_amount.
-- Tables: payments.
-- (Interview list #57.)


--@Q72
-- [Med] People board in turn order. The bus holds 1000 kg. Name the last person who fits. Column: person_name.
-- Tables: bus_queue.
-- (Interview list #58.)


--@Q73
-- [Med] 7-day moving totals: for each date that has 6 earlier days, the amount over that 7-day window and its daily average (2 decimals). Every date has visits. Columns: visited_on, amount, average.
-- Tables: visits.
-- (Interview list #59.)


--@Q74
-- [Med] Two rows in one column: the user who rated the most movies (ties: first name alphabetically), then the movie with the best average rating in February 2024 (ties: first title alphabetically). Column: result.
-- Tables: raters, movies, movie_ratings.
-- (Interview list #60.)


--@Q75
-- [Med] Profit or loss per stock (sells minus buys). Columns: stock_name, capital.
-- Tables: trades.
-- (Interview list #61.)


--@Q76
-- [Med] Count accounts in 'Low' (under 20000), 'Average' (20000 to 50000 inclusive) and 'High' (over 50000). All three rows always appear. Columns: category, accounts.
-- Tables: accounts.
-- (Interview list #62.)


--@Q77
-- [Med] Each signed-up user's confirmation rate: confirmed / all requests, 2 decimals, 0 if none. Columns: user_id, rate.
-- Tables: signups, confirmations.
-- (Interview list #63.)


--@Q78
-- [Med] Per date: sum of odd amounts and sum of even amounts (0 if none). Columns: entry_date, odd_sum, even_sum.
-- Tables: ledger.
-- (Interview list #64.)


--@Q79
-- [Med] Students who improved: in one subject, their latest score beats their first score (needs two exams). Columns: student_id, subject, first_score, latest_score.
-- Tables: score_history.
-- (Interview list #65.)


--@Q80
-- [Med] For each sample flag (1/0): starts with ATG; ends with TAA, TAG or TGA; contains ATAT; has 3 or more G in a row. Columns: sample_id, has_start, has_stop, has_atat, has_ggg.
-- Tables: dna.
-- (Interview list #66.)


--@Q81
-- [Med] Users who went from free trial to paid: their average minutes during the trial and during paid, 2 decimals. Columns: user_id, trial_avg, paid_avg.
-- Tables: sub_activity.
-- (Interview list #67.)


--@Q82
-- [Med] Product pairs bought by at least 3 of the same users (smaller id first). Columns: product1, product2, customers.
-- Tables: purchases, products.
-- (Interview list #68.)


--@Q83
-- [Med] For each season (Winter = Dec-Feb, Spring = Mar-May, Summer = Jun-Aug, Fall = Sep-Nov), the category with the most units; tie: more revenue, then category name. Columns: season, category, units, revenue.
-- Tables: sales, products.
-- (Interview list #69.)


--@Q84
-- [Med] Employees whose last 3 reviews rose strictly each time. Show the gain from the first of those 3 to the last. Columns: emp_id, gain.
-- Tables: perf_reviews.
-- (Interview list #70.)


--@Q85
-- [Med] Recovered patients: a Positive test followed later by a Negative one. Days from their first positive to the first negative after it. Columns: patient_id, name, days.
-- Tables: covid_tests.
-- (Interview list #71.)


--@Q86
-- [Med] Drivers whose average km per liter (average of each trip's ratio) in Jul-Dec 2024 beats Jan-Jun 2024. They need trips in both. Columns: driver_id, improvement (2 decimals).
-- Tables: fuel_trips.
-- (Interview list #72.)


--@Q87
-- [Med] A week (Monday to Sunday) with more than 20 meeting hours is overbooked. Employees with at least 2 such weeks. Columns: emp_id, weeks.
-- Tables: meetings.
-- (Interview list #73.)


--@Q88
-- [Med] Stores with at least 3 products where the dearest product has less stock than the cheapest. Columns: store_id, dearest, cheapest, ratio (cheapest qty / dearest qty, 2 decimals).
-- Tables: inventory.
-- (Interview list #74.)


--@Q89
-- [Med] Each person written as Name(X), X being the first letter of their occupation. Column: label.
-- Tables: occupations.
-- (Interview list #75.)


--@Q90
-- [Med] Turn occupations into columns: Doctor, Professor, Singer, Actor, names alphabetical down each column, NULL where a column runs out. Columns: doctor, professor, singer, actor.
-- Tables: occupations.
-- (Interview list #76.)


--@Q91
-- [Med] Per company: founder and counts of DISTINCT lead, senior, manager and employee codes. Columns: company_code, founder, leads, seniors, managers, employees.
-- Tables: companies, company_staff.
-- (Interview list #78.)


--@Q92
-- [Med] Manhattan distance between (smallest lat, smallest lon) and (largest lat, largest lon), 4 decimals. Column: distance.
-- Tables: stations.
-- (Interview list #79.)


--@Q93
-- [Med] Straight-line (Euclidean) distance between (smallest lat, smallest lon) and (largest lat, largest lon), 2 decimals. Column: distance.
-- Tables: stations.
-- (Interview list #80.)


--@Q94
-- [Med] Median latitude, 2 decimals. Column: median.
-- Tables: stations.
-- (Interview list #81.)


--@Q95
-- [Med] A report card: name, grade, marks. Students below grade 8 show NULL instead of a name. Columns: name, grade, marks.
-- Tables: exam_scores, grades.
-- (Interview list #82.)


--@Q96
-- [Med] Coders who got full score on more than one DIFFERENT challenge. Columns: hacker_id, name.
-- Tables: coders, tasks_coding, submissions.
-- (Interview list #83.)


--@Q97
-- [Med] For good wands (is_evil = 0), the cheapest wand for each (power, age). Columns: id, age, coins, power.
-- Tables: wands.
-- (Interview list #84.)


--@Q98
-- [Med] Challenges created per coder. If several coders share a count that is NOT the maximum, drop them all. Columns: hacker_id, name, total.
-- Tables: coders, created_challenges.
-- (Interview list #85.)


--@Q99
-- [Med] Total score per coder = the sum of their BEST score on each challenge. Leave out zero totals. Columns: hacker_id, name, total.
-- Tables: coders, submissions.
-- (Interview list #86.)


--@Q100
-- [Med] Tasks that run back to back (one ends the day the next starts) form a project. Columns: start_date, end_date.
-- Tables: work_tasks.
-- (Interview list #87.)


--@Q101
-- [Med] Graduates whose best friend was offered a higher salary than they were. Column: name.
-- Tables: grads, best_friends, packages.
-- (Interview list #88.)


--@Q102
-- [Med] Symmetric pairs: (x,y) where (y,x) also exists as another row. List each once with x <= y. Columns: x, y.
-- Tables: xy_pairs.
-- (Interview list #89.)


--@Q103
-- [Med] All prime numbers up to 100, joined with & into one string. No tables needed. Column: primes.
-- (Interview list #90.)


--@Q104
-- [Hard] Daily cancellation rate for 2024-10-01 to 2024-10-03, ignoring trips whose client or driver is banned. 2 decimals. Columns: day, rate.
-- Tables: taxi_trips, banned.
-- (Interview list #92.)


--@Q105
-- [Hard] Rows that belong to a run of 3 or more consecutive ids each with at least 100 people. Columns: id, visit_date, people.
-- Tables: stadium.
-- (Interview list #93.)


--@Q106
-- [Hard] Capitalise every word, including each part of a hyphenated word, and lowercase the rest. Columns: content_id, original, converted.
-- Tables: posts.
-- (Interview list #94.)


--@Q107
-- [Hard] Invalid IPv4 addresses (not exactly four parts, a part over 255, or a part with a leading zero) and how often each appears. Columns: ip, times.
-- Tables: ip_logs.
-- (Interview list #95.)


--@Q108
-- [Hard] For every person: level (top boss = 1), team_size (everyone below, direct or not) and budget (own salary plus everyone below). Columns: emp_id, level, team_size, budget.
-- Tables: staff.
-- (Interview list #96.)


--@Q109
-- [Hard] Pairs of product categories bought by at least 3 of the same users (alphabetical order within a pair). Columns: category1, category2, customers.
-- Tables: purchases, products.
-- (Interview list #97.)


--@Q110
-- [Hard] Per day from 2024-03-01: how many hackers have submitted EVERY day so far, and the day's busiest hacker (most submissions, ties to the lowest id). Columns: submission_date, streakers, top_hacker.
-- Tables: daily_subs.
-- (Interview list #99.)


--@Q111
-- [Hard] Per contest: total views and total submissions across its colleges. Skip contests where both are 0. Columns: contest_id, owner, views, submits.
-- Tables: contests, contest_colleges, view_stats, submit_stats.
-- (Interview list #100.)


