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
WITH totals AS (
  SELECT p.category, p.name, SUM(oi.qty * oi.unit_price) AS rev
  FROM orders o
  JOIN order_items oi ON oi.order_id = o.order_id
  JOIN products p     ON p.product_id = oi.product_id
  WHERE o.status = 'paid'
  GROUP BY p.category, p.name
), ranked AS (
  SELECT *, RANK() OVER (PARTITION BY category ORDER BY rev DESC) AS rk
  FROM totals
)
SELECT *
FROM ranked
WHERE rk <= 3
ORDER BY category, rk;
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

--@Q21
SELECT p.first_name, p.last_name, a.city, a.state FROM people p LEFT JOIN addresses a ON a.person_id=p.person_id;

--@Q22
SELECT w.id FROM weather w JOIN weather y ON y.record_date = w.record_date - 1 WHERE w.temp > y.temp;

--@Q23
SELECT player_id, MIN(event_date) FROM activity GROUP BY player_id;

--@Q24
SELECT s.name, b.bonus FROM staff s LEFT JOIN bonus b USING (emp_id) WHERE b.bonus < 1000 OR b.bonus IS NULL;

--@Q25
SELECT name FROM referrals WHERE referee_id IS DISTINCT FROM 2;

--@Q26
SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*) = (SELECT MAX(n) FROM (SELECT COUNT(*) n FROM orders GROUP BY customer_id) t);

--@Q27
SELECT name, population, area FROM countries WHERE area >= 3000000 OR population >= 25000000;

--@Q28
SELECT class FROM enrollments GROUP BY class HAVING COUNT(DISTINCT student) >= 5;

--@Q29
SELECT name FROM reps r WHERE NOT EXISTS (SELECT 1 FROM deals d JOIN firms f USING (com_id) WHERE d.sales_id=r.sales_id AND f.name='RED');

--@Q30
SELECT x,y,z, CASE WHEN x+y>z AND x+z>y AND y+z>x THEN 'Yes' ELSE 'No' END FROM segments;

--@Q31
SELECT MAX(num) FROM (SELECT num FROM numbers GROUP BY num HAVING COUNT(*)=1) t;

--@Q32
SELECT movie_id,title,rating FROM movies WHERE movie_id % 2 = 1 AND description <> 'boring' ORDER BY rating DESC;

--@Q33
SELECT id,name, CASE sex WHEN 'm' THEN 'f' WHEN 'f' THEN 'm' ELSE sex END, salary FROM salaries;

--@Q34
SELECT actor_id,director_id FROM credits GROUP BY actor_id,director_id HAVING COUNT(*)>=3;

--@Q35
SELECT p.name, EXTRACT(YEAR FROM s.sale_date)::int, s.price FROM sales s JOIN products p USING (product_id);

--@Q36
SELECT project_id, ROUND(AVG(years),2) FROM project JOIN engineers USING (emp_id) GROUP BY project_id;

--@Q37
SELECT p.product_id,p.name FROM sales s JOIN products p USING (product_id) GROUP BY p.product_id,p.name HAVING MIN(sale_date)>='2023-01-01' AND MAX(sale_date)<='2023-03-31';

--@Q38
SELECT activity_date, COUNT(DISTINCT user_id) FROM user_actions WHERE activity_date BETWEEN DATE '2024-07-27' - 29 AND '2024-07-27' GROUP BY activity_date;

--@Q39
SELECT DISTINCT author_id FROM article_views WHERE author_id=viewer_id;

--@Q40
SELECT id, SUM(revenue) FILTER (WHERE month='Jan'), SUM(revenue) FILTER (WHERE month='Feb'), SUM(revenue) FILTER (WHERE month='Mar') FROM dept_revenue GROUP BY id;

--@Q41
SELECT query_name, ROUND(AVG(rating::numeric/position),2), ROUND(100.0*AVG((rating<3)::int),2) FROM queries GROUP BY query_name;

--@Q42
SELECT p.product_id, ROUND(COALESCE(SUM(p.price*u.units)::numeric/NULLIF(SUM(u.units),0),0),2) FROM price_periods p LEFT JOIN units_sold u ON u.product_id=p.product_id AND u.purchase_date BETWEEN p.start_date AND p.end_date GROUP BY p.product_id;

--@Q43
SELECT s.student_id,s.name,j.subject_name,COUNT(e.student_id) FROM students s CROSS JOIN subjects j LEFT JOIN exams e ON e.student_id=s.student_id AND e.subject_name=j.subject_name GROUP BY 1,2,3;

--@Q44
SELECT p.name, SUM(i.qty) FROM order_items i JOIN orders o USING (order_id) JOIN products p USING (product_id) WHERE o.order_date >= '2024-02-01' AND o.order_date < '2024-03-01' GROUP BY p.product_id,p.name HAVING SUM(i.qty)>=10;

--@Q45
SELECT b.unique_id, e.name FROM employees e LEFT JOIN badges b USING (emp_id);

--@Q46
SELECT r.name, COALESCE(SUM(t.distance),0) FROM riders r LEFT JOIN rides t ON t.user_id=r.id GROUP BY r.id,r.name;

--@Q47
SELECT * FROM cities WHERE code='JPN';

--@Q48
SELECT * FROM cities WHERE code='USA' AND population>100000;

--@Q49
SELECT name FROM exam_scores WHERE marks>75;

--@Q50
SELECT DISTINCT name FROM exam_scores WHERE lower(right(name,1)) IN ('a','e','i','o','u');

--@Q51
SELECT x,y,z, CASE WHEN x+y<=z OR x+z<=y OR y+z<=x THEN 'Not A Triangle' WHEN x=y AND y=z THEN 'Equilateral' WHEN x=y OR y=z OR x=z THEN 'Isosceles' ELSE 'Scalene' END FROM segments;

--@Q52
SELECT MAX(population)-MIN(population) FROM cities;

--@Q53
SELECT CEIL(AVG(salary) - AVG(REPLACE(salary::text,'0','')::int)) FROM wages;

--@Q54
SELECT months*salary, COUNT(*) FROM pay GROUP BY 1 ORDER BY 1 DESC LIMIT 1;

--@Q55
SELECT n.continent, SUM(c.population) FROM cities c JOIN nations n USING (code) GROUP BY n.continent;

--@Q56
SELECT c.name FROM cities c JOIN nations n USING (code) WHERE n.continent='Africa';

--@Q57
SELECT (SELECT DISTINCT salary FROM employees WHERE salary IS NOT NULL ORDER BY salary DESC OFFSET 2 LIMIT 1);

--@Q58
SELECT score, DENSE_RANK() OVER (ORDER BY score DESC) FROM scores;

--@Q59
SELECT DISTINCT a.num FROM num_log a JOIN num_log b ON b.id=a.id+1 AND b.num=a.num JOIN num_log c ON c.id=a.id+2 AND c.num=a.num;

--@Q60
SELECT d.dept_name,e.name,e.salary FROM employees e JOIN departments d USING (dept_id) WHERE e.salary=(SELECT MAX(salary) FROM employees x WHERE x.dept_id=e.dept_id);

--@Q61
SELECT m.name FROM staff m JOIN staff e ON e.boss_id=m.emp_id GROUP BY m.emp_id,m.name HAVING COUNT(*)>=5;

--@Q62
SELECT ROUND(SUM(tiv_2016)::numeric,2) FROM policies WHERE tiv_2015 IN (SELECT tiv_2015 FROM policies GROUP BY tiv_2015 HAVING COUNT(*)>1) AND (lat,lon) IN (SELECT lat,lon FROM policies GROUP BY lat,lon HAVING COUNT(*)=1);

--@Q63
SELECT id, COUNT(*) FROM (SELECT requester_id id FROM friend_requests UNION ALL SELECT accepter_id FROM friend_requests) t GROUP BY id HAVING COUNT(*)=(SELECT MAX(n) FROM (SELECT COUNT(*) n FROM (SELECT requester_id id FROM friend_requests UNION ALL SELECT accepter_id FROM friend_requests) u GROUP BY id) v);

--@Q64
SELECT id, CASE WHEN p_id IS NULL THEN 'Root' WHEN id IN (SELECT p_id FROM tree WHERE p_id IS NOT NULL) THEN 'Inner' ELSE 'Leaf' END FROM tree;

--@Q65
SELECT CASE WHEN id%2=0 THEN id-1 WHEN id=(SELECT MAX(id) FROM seats) THEN id ELSE id+1 END, student FROM seats;

--@Q66
SELECT customer_id FROM bought GROUP BY customer_id HAVING COUNT(DISTINCT product_key)=(SELECT COUNT(*) FROM product_keys);

--@Q67
SELECT product_id, EXTRACT(YEAR FROM sale_date)::int, quantity, price FROM sales s WHERE EXTRACT(YEAR FROM sale_date)=(SELECT EXTRACT(YEAR FROM MIN(sale_date)) FROM sales x WHERE x.product_id=s.product_id);

--@Q68
SELECT c.name,c.signup_date,COUNT(o.order_id) FROM customers c LEFT JOIN orders o ON o.customer_id=c.customer_id AND o.order_date>='2024-03-01' AND o.order_date<'2024-04-01' GROUP BY c.customer_id,c.name,c.signup_date;

--@Q69
SELECT p.product_id, COALESCE((SELECT new_price FROM price_changes x WHERE x.product_id=p.product_id AND change_date<='2024-08-16' ORDER BY change_date DESC LIMIT 1),10) FROM (SELECT DISTINCT product_id FROM price_changes) p;

--@Q70
SELECT ROUND(100.0*AVG((order_date=pref_date)::int),2) FROM deliveries WHERE (customer_id,order_date) IN (SELECT customer_id,MIN(order_date) FROM deliveries GROUP BY customer_id);

--@Q71
SELECT to_char(trans_date,'YYYY-MM'), country, COUNT(*), COUNT(*) FILTER (WHERE state='approved'), SUM(amount), COALESCE(SUM(amount) FILTER (WHERE state='approved'),0) FROM payments GROUP BY 1,2;

--@Q72
SELECT person_name FROM (SELECT person_name,turn,SUM(weight) OVER (ORDER BY turn) w FROM bus_queue) t WHERE w<=1000 ORDER BY turn DESC LIMIT 1;

--@Q73
SELECT visited_on, amt, ROUND(avg,2) FROM (SELECT visited_on, SUM(a) OVER w amt, AVG(a) OVER w avg, ROW_NUMBER() OVER w rn FROM (SELECT visited_on,SUM(amount) a FROM visits GROUP BY 1) d WINDOW w AS (ORDER BY visited_on ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)) t WHERE rn>=7;

--@Q74
(SELECT r.name FROM raters r JOIN movie_ratings m USING (user_id) GROUP BY r.user_id,r.name ORDER BY COUNT(*) DESC, r.name LIMIT 1) UNION ALL (SELECT v.title FROM movies v JOIN movie_ratings m USING (movie_id) WHERE created_at>='2024-02-01' AND created_at<'2024-03-01' GROUP BY v.movie_id,v.title ORDER BY AVG(m.rating) DESC, v.title LIMIT 1);

--@Q75
SELECT stock_name, SUM(CASE operation WHEN 'Sell' THEN price ELSE -price END) FROM trades GROUP BY stock_name;

--@Q76
SELECT c.category, COUNT(a.account_id) FROM (VALUES ('Low'),('Average'),('High')) c(category) LEFT JOIN accounts a ON c.category = CASE WHEN a.income<20000 THEN 'Low' WHEN a.income<=50000 THEN 'Average' ELSE 'High' END GROUP BY c.category;

--@Q77
SELECT s.user_id, ROUND(COALESCE(AVG((c.action='confirmed')::int),0),2) FROM signups s LEFT JOIN confirmations c USING (user_id) GROUP BY s.user_id;

--@Q78
SELECT entry_date, COALESCE(SUM(amount) FILTER (WHERE amount%2<>0),0), COALESCE(SUM(amount) FILTER (WHERE amount%2=0),0) FROM ledger GROUP BY entry_date;

--@Q79
SELECT DISTINCT student_id, subject, f, l FROM (SELECT student_id,subject, FIRST_VALUE(score) OVER (PARTITION BY student_id,subject ORDER BY exam_date) f, FIRST_VALUE(score) OVER (PARTITION BY student_id,subject ORDER BY exam_date DESC) l FROM score_history) t WHERE l>f;

--@Q80
SELECT sample_id, (seq ~ '^ATG')::int, (seq ~ '(TAA|TAG|TGA)$')::int, (seq ~ 'ATAT')::int, (seq ~ 'GGG')::int FROM dna;

--@Q81
SELECT user_id, ROUND(AVG(minutes) FILTER (WHERE activity_type='free_trial'),2), ROUND(AVG(minutes) FILTER (WHERE activity_type='paid'),2) FROM sub_activity GROUP BY user_id HAVING COUNT(*) FILTER (WHERE activity_type='paid')>0 AND COUNT(*) FILTER (WHERE activity_type='free_trial')>0;

--@Q82
SELECT a.product_id,b.product_id,COUNT(DISTINCT a.user_id) FROM purchases a JOIN purchases b ON a.user_id=b.user_id AND a.product_id<b.product_id GROUP BY 1,2 HAVING COUNT(DISTINCT a.user_id)>=3;

--@Q83
SELECT DISTINCT ON (season) season, category, units, revenue FROM (SELECT CASE WHEN EXTRACT(MONTH FROM sale_date) IN (12,1,2) THEN 'Winter' WHEN EXTRACT(MONTH FROM sale_date) IN (3,4,5) THEN 'Spring' WHEN EXTRACT(MONTH FROM sale_date) IN (6,7,8) THEN 'Summer' ELSE 'Fall' END season, p.category, SUM(quantity) units, SUM(quantity*s.price) revenue FROM sales s JOIN products p USING (product_id) GROUP BY 1,2) t ORDER BY season, units DESC, revenue DESC, category;

--@Q84
SELECT emp_id, MAX(rating) FILTER (WHERE rn=1) - MAX(rating) FILTER (WHERE rn=3) FROM (SELECT emp_id,rating,ROW_NUMBER() OVER (PARTITION BY emp_id ORDER BY review_date DESC) rn FROM perf_reviews) t WHERE rn<=3 GROUP BY emp_id HAVING COUNT(*)=3 AND MAX(rating) FILTER (WHERE rn=1) > MAX(rating) FILTER (WHERE rn=2) AND MAX(rating) FILTER (WHERE rn=2) > MAX(rating) FILTER (WHERE rn=3);

--@Q85
SELECT p.patient_id,p.name,MIN(n.test_date)-p.d FROM (SELECT patient_id,name,MIN(test_date) d FROM covid_tests WHERE result='Positive' GROUP BY 1,2) p JOIN covid_tests n ON n.patient_id=p.patient_id AND n.result='Negative' AND n.test_date>p.d GROUP BY p.patient_id,p.name,p.d;

--@Q86
SELECT driver_id, ROUND(b-a,2) FROM (SELECT driver_id, AVG(km::numeric/liters) FILTER (WHERE trip_date<'2024-07-01') a, AVG(km::numeric/liters) FILTER (WHERE trip_date>='2024-07-01') b FROM fuel_trips GROUP BY driver_id) t WHERE b>a;

--@Q87
SELECT emp_id, COUNT(*) FROM (SELECT emp_id, date_trunc('week',meeting_date) w FROM meetings GROUP BY 1,2 HAVING SUM(hours)>20) t GROUP BY emp_id HAVING COUNT(*)>=2;

--@Q88
SELECT store_id, (array_agg(product_name ORDER BY price DESC))[1], (array_agg(product_name ORDER BY price))[1], ROUND((array_agg(quantity ORDER BY price))[1]::numeric/(array_agg(quantity ORDER BY price DESC))[1],2) FROM inventory GROUP BY store_id HAVING COUNT(*)>=3 AND (array_agg(quantity ORDER BY price DESC))[1] < (array_agg(quantity ORDER BY price))[1];

--@Q89
SELECT name || '(' || left(occupation,1) || ')' FROM occupations;

--@Q90
SELECT MAX(name) FILTER (WHERE occupation='Doctor'), MAX(name) FILTER (WHERE occupation='Professor'), MAX(name) FILTER (WHERE occupation='Singer'), MAX(name) FILTER (WHERE occupation='Actor') FROM (SELECT name,occupation,ROW_NUMBER() OVER (PARTITION BY occupation ORDER BY name) rn FROM occupations) t GROUP BY rn;

--@Q91
SELECT c.company_code,c.founder,COUNT(DISTINCT s.lead_code),COUNT(DISTINCT s.senior_code),COUNT(DISTINCT s.manager_code),COUNT(DISTINCT s.employee_code) FROM companies c JOIN company_staff s USING (company_code) GROUP BY 1,2;

--@Q92
SELECT ROUND((MAX(lat)-MIN(lat))+(MAX(lon)-MIN(lon)),4) FROM stations;

--@Q93
SELECT ROUND(sqrt(power(MAX(lat)-MIN(lat),2)+power(MAX(lon)-MIN(lon),2))::numeric,2) FROM stations;

--@Q94
SELECT ROUND(percentile_cont(0.5) WITHIN GROUP (ORDER BY lat)::numeric,2) FROM stations;

--@Q95
SELECT CASE WHEN g.grade>=8 THEN s.name END, g.grade, s.marks FROM exam_scores s JOIN grades g ON s.marks BETWEEN g.min_mark AND g.max_mark;

--@Q96
SELECT c.hacker_id,c.name FROM submissions s JOIN tasks_coding t USING (challenge_id) JOIN coders c USING (hacker_id) WHERE s.score=t.full_score GROUP BY 1,2 HAVING COUNT(DISTINCT s.challenge_id)>1;

--@Q97
SELECT id,age,coins,power FROM wands w WHERE is_evil=0 AND coins=(SELECT MIN(coins) FROM wands x WHERE x.is_evil=0 AND x.power=w.power AND x.age=w.age);

--@Q98
WITH c AS (SELECT hacker_id,COUNT(*) n FROM created_challenges GROUP BY 1) SELECT hacker_id,name,n FROM c JOIN coders USING (hacker_id) WHERE n=(SELECT MAX(n) FROM c) OR (SELECT COUNT(*) FROM c x WHERE x.n=c.n)=1;

--@Q99
SELECT c.hacker_id,c.name,SUM(b) FROM (SELECT hacker_id,challenge_id,MAX(score) b FROM submissions GROUP BY 1,2) t JOIN coders c USING (hacker_id) GROUP BY 1,2 HAVING SUM(b)>0;

--@Q100
SELECT MIN(start_date), MAX(end_date) FROM (SELECT start_date,end_date, end_date - (ROW_NUMBER() OVER (ORDER BY end_date))::int g FROM work_tasks) t GROUP BY g;

--@Q101
SELECT g.name FROM grads g JOIN best_friends f USING (id) JOIN packages me ON me.id=g.id JOIN packages you ON you.id=f.friend_id WHERE you.salary>me.salary;

--@Q102
SELECT x,y FROM xy_pairs WHERE x<y AND (y,x) IN (SELECT x,y FROM xy_pairs) UNION SELECT x,y FROM xy_pairs WHERE x=y GROUP BY x,y HAVING COUNT(*)>1;

--@Q103
SELECT string_agg(n::text,'&' ORDER BY n) FROM generate_series(2,100) n WHERE NOT EXISTS (SELECT 1 FROM generate_series(2,n-1) d WHERE d<n AND n%d=0);

--@Q104
SELECT request_at, ROUND(AVG((status<>'completed')::int),2) FROM taxi_trips WHERE client_id NOT IN (SELECT user_id FROM banned) AND driver_id NOT IN (SELECT user_id FROM banned) AND request_at BETWEEN '2024-10-01' AND '2024-10-03' GROUP BY request_at;

--@Q105
SELECT id,visit_date,people FROM (SELECT *, COUNT(*) OVER (PARTITION BY g) c FROM (SELECT *, id - ROW_NUMBER() OVER (ORDER BY id) g FROM stadium WHERE people>=100) a) b WHERE c>=3;

--@Q106
SELECT content_id, content_text, initcap(content_text) FROM posts;

--@Q107
SELECT ip, COUNT(*) FROM ip_logs WHERE ip !~ '^((25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])$' GROUP BY ip;

--@Q108
WITH RECURSIVE l AS (SELECT emp_id,1 lvl FROM staff WHERE boss_id IS NULL UNION ALL SELECT s.emp_id,l.lvl+1 FROM staff s JOIN l ON s.boss_id=l.emp_id), u AS (SELECT emp_id root, emp_id id FROM staff UNION ALL SELECT u.root, s.emp_id FROM u JOIN staff s ON s.boss_id=u.id) SELECT l.emp_id,l.lvl,COUNT(*)-1,SUM(s.salary) FROM l JOIN u ON u.root=l.emp_id JOIN staff s ON s.emp_id=u.id GROUP BY 1,2;

--@Q109
WITH u AS (SELECT DISTINCT user_id,category FROM purchases JOIN products USING (product_id)) SELECT a.category,b.category,COUNT(*) FROM u a JOIN u b ON a.user_id=b.user_id AND a.category<b.category GROUP BY 1,2 HAVING COUNT(*)>=3;

--@Q110
WITH d AS (SELECT submission_date dt,hacker_id,COUNT(*) n FROM daily_subs GROUP BY 1,2), s AS (SELECT dt,hacker_id, DENSE_RANK() OVER (ORDER BY dt) day_no, ROW_NUMBER() OVER (PARTITION BY hacker_id ORDER BY dt) seen FROM d) SELECT x.dt, (SELECT COUNT(*) FROM s WHERE s.dt=x.dt AND s.seen=s.day_no), (SELECT hacker_id FROM d WHERE d.dt=x.dt ORDER BY n DESC, hacker_id LIMIT 1) FROM (SELECT DISTINCT dt FROM d) x;

--@Q111
SELECT c.contest_id,c.owner,SUM(COALESCE(v.v,0)),SUM(COALESCE(s.s,0)) FROM contests c JOIN contest_colleges k USING (contest_id) LEFT JOIN (SELECT college_id,SUM(views) v FROM view_stats GROUP BY 1) v USING (college_id) LEFT JOIN (SELECT college_id,SUM(submits) s FROM submit_stats GROUP BY 1) s USING (college_id) GROUP BY 1,2 HAVING SUM(COALESCE(v.v,0))+SUM(COALESCE(s.s,0))>0;

