"""Extra test cases for the PySpark problems, added by harness_spark.run on top of the case written next to each problem.

Kept apart from the problem files so that new cases reach existing profiles (your answer files are never overwritten).
Each case only checks what the problem statement asks for: empty tables, NULLs, ties and exact boundaries.
"""
from harness_spark import case, plan_text
from pyspark.sql import functions as F


def table(schema, columns):
    """Cases for one-table problems: `schema` in, `columns` out."""
    return lambda rows, expected, args=(): case([(schema, rows)], (columns, expected), args=args)


def two(schema_a, schema_b, columns):
    return lambda a, b, expected: case([(schema_a, a), (schema_b, b)], (columns, expected))


# ---------------------------------------------------------------- 01 DataFrame basics
people = table("id long, first_name string, last_name string, age int", ["id", "full_name", "age_next_year"])
orders = table("order_id long, status string, amount double, region string", ["order_id", "status", "amount", "region"])
spend = table("id long, spend double", ["id", "spend", "tier"])
emails = table("id long, email string", ["id", "email_clean", "domain"])
ship = table("id long, ordered string, shipped string", ["id", "days", "order_month", "is_weekend_order"])
nulls = table("device string, temp double, hum double", ["column_name", "null_count", "null_pct"])

# ---------------------------------------------------------------- 02 aggregations & joins
revenue = table("order_id long, region string, amount double, status string", ["region", "orders", "revenue", "avg_amount"])
no_orders = two("id long, name string", "order_id long, customer_id long", ["id", "name"])
with_customer = two("id long, customer_id long, amount double", "id long, name string, country string",
                    ["order_id", "customer_name", "country", "amount"])
pivot = table("region string, status string", ["region", "paid", "refunded", "cancelled"])
big_orders = two("id long, name string", "customer_id long, amount double", ["id", "name"])
managers = table("emp_id long, name string, manager_id long", ["employee", "manager"])

# ---------------------------------------------------------------- 03 windows
running = table("customer_id string, paid_at string, amount double", ["customer_id", "paid_at", "amount", "running_total"])
top_n = table("dept string, emp string, amount double", ["dept", "emp", "amount", "rnk"])
delta = table("sensor string, ts int, value double", ["sensor", "ts", "value", "prev_value", "change"])
latest = table("id long, ver int, val string, updated_at string", ["id", "ver", "val", "updated_at"])
streak = table("user_id long, login_date string", ["user_id", "longest_streak"])
sessions = table("user_id long, event_ts string", ["user_id", "session_no", "start_ts", "end_ts", "n_events"])
pct = table("region string, amount double", ["region", "amount", "pct"])
dedup = table("device string, event_id string, value double", ["device", "event_id", "value"])
zoh = two("sensor_id string, ts int, value int", "sensor_id string, name string, start_ts int, end_ts int", ["stage", "s", "e", "value"])
scd2 = two("order_id long, customer_id long, order_date string", "customer_id long, plan string, valid_from string, valid_to string",
           ["order_id", "customer_id", "order_date", "plan"])
moving = table("day int, v double", ["day", "v", "ma3"])

# ---------------------------------------------------------------- 04 complex types
tags = table("id long, tags array<string>", ["id", "tag"])
summary = table("post_id long, tag string", ["post_id", "tags", "n_tags"])
json_events = table("id long, payload string", ["id", "user", "amount", "total_qty"])
flatten = table("id long, addr struct<city:string, geo:struct<lat:double, lon:double>>", ["id", "city", "lat", "lon"])
attrs = table("id long, attrs map<string,string>", ["id", "color", "size_num"])


def at(hm, day="01"):
    return f"2024-05-{day} {hm}:00"


EXTRA = {
    "select_and_rename": [
        people([], []),
        people([(1, "Cher", None, 0)], [(1, "Cher", 1)]),
        people([(1, "Mary Jane", "Watson", 20), (2, "Jo", "van Dyke", 99)], [(1, "Mary Jane Watson", 21), (2, "Jo van Dyke", 100)]),
        people([(5, "A", "B", 1), (6, "A", "B", 1)], [(5, "A B", 2), (6, "A B", 2)]),
    ],
    "filter_not_eu": [
        orders([], []),
        orders([(1, "paid", 50.01, None), (2, "paid", 50.0, None), (3, "paid", 49.99, "US")], [(1, "paid", 50.01, None)]),
        orders([(1, "paid", 900.0, "EU"), (2, "refunded", 900.0, "EU")], []),
        orders([(1, "paid", None, "US"), (2, "paid", None, None), (3, "cancelled", 60.0, None)], [(3, "cancelled", 60.0, None)]),
    ],
    "tier_customers": [
        spend([], []),
        spend([(1, 499.99), (2, 0.0), (3, -5.0)], [(1, 499.99, "bronze"), (2, 0.0, "bronze"), (3, -5.0, "bronze")]),
        spend([(1, 500.01), (2, 1000.01)], [(1, 500.01, "silver"), (2, 1000.01, "gold")]),
        spend([(1, None), (2, None)], [(1, None, "unknown"), (2, None, "unknown")]),
    ],
    "clean_emails": [
        emails([], []),
        emails([(1, None), (2, "nobody"), (3, "")], []),
        emails([(7, "MIXED.Case+tag@Sub.Domain.CO")], [(7, "mixed.case+tag@sub.domain.co", "sub.domain.co")]),
        emails([(1, "a@b.com   "), (2, "   a@b.com")], [(1, "a@b.com", "b.com"), (2, "a@b.com", "b.com")]),
    ],
    "days_to_ship": [
        ship([], []),
        ship([(1, "2026-03-09", "2026-03-09")], [(1, 0, 3, False)]),
        ship([(1, "2026-03-08", "2026-03-09"), (2, "2026-03-06", None)], [(1, 1, 3, True), (2, None, 3, False)]),
        ship([(1, "2025-12-31", "2026-01-02"), (2, "2024-02-28", "2024-03-01")], [(1, 2, 12, False), (2, 2, 2, False)]),
    ],
    "null_report": [
        nulls([("a", 1.0, 2.0)], [("device", 0, 0.0), ("temp", 0, 0.0), ("hum", 0, 0.0)]),
        nulls([(None, None, None), (None, None, None)], [("device", 2, 100.0), ("temp", 2, 100.0), ("hum", 2, 100.0)]),
        nulls([(None, 1.0, 1.0), ("b", None, 1.0), ("c", None, 1.0)], [("device", 1, 33.33), ("temp", 2, 66.67), ("hum", 0, 0.0)]),
    ],
    "revenue_by_region": [
        revenue([], []),
        revenue([(1, "A", 100.0, "paid"), (2, "B", 99.99, "paid"), (3, "C", 500.0, "cancelled")], [("A", 1, 100.0, 100.0)]),
        revenue([(1, "A", 60.0, "paid"), (2, "A", 60.0, "paid"), (3, "A", None, "paid"), (4, "A", None, "refunded")], [("A", 3, 120.0, 60.0)]),
        revenue([(1, "A", None, "paid"), (2, "B", 200.0, "paid"), (3, "B", 400.0, "paid")], [("B", 2, 600.0, 300.0)]),
    ],
    "customers_without_orders": [
        no_orders([(1, "Ann"), (2, "Bo")], [], [(1, "Ann"), (2, "Bo")]),
        no_orders([(1, "Ann"), (2, "Bo")], [(10, 1), (11, 2), (12, 2)], []),
        no_orders([(1, "Ann")], [(10, None), (11, None)], [(1, "Ann")]),
        no_orders([], [(10, 1)], []),
        no_orders([(1, "Sam"), (2, "Sam")], [(10, 1), (11, 99)], [(2, "Sam")]),
    ],
    "orders_with_customer": [
        with_customer([], [(1, "Ann", "US")], []),
        with_customer([(1, 5, 2.0)], [], [(1, "UNKNOWN", None, 2.0)]),
        with_customer([(1, None, 3.0), (2, 1, 4.0)], [(1, "Ann", "US")], [(1, "UNKNOWN", None, 3.0), (2, "Ann", "US", 4.0)]),
        with_customer([(10, 7, 1.0), (7, 10, 2.0)], [(7, "Gil", None), (10, "Jo", "JP")], [(10, "Gil", None, 1.0), (7, "Jo", "JP", 2.0)]),
    ],
    "pivot_status_counts": [
        pivot([], []),
        pivot([("A", "paid"), ("A", "paid")], [("A", 2, 0, 0)]),
        pivot([("A", "lost"), ("B", "refunded")], [("A", 0, 0, 0), ("B", 0, 1, 0)]),
        pivot([("A", "cancelled")] * 5 + [("A", "refunded")] * 2 + [("A", "paid")], [("A", 1, 2, 5)]),
    ],
    "customers_with_big_orders": [
        big_orders([(1, "Ann")], [], []),
        big_orders([(1, "Ann"), (2, "Bo")], [(1, 100.0), (2, 99.0), (2, None)], []),
        big_orders([(1, "Ann"), (2, "Ann")], [(1, 500.0), (2, 500.0), (9, 900.0)], [(1, "Ann"), (2, "Ann")]),
        big_orders([(1, "Ann"), (2, "Bo")], [(1, 101.0), (1, 101.0), (1, 101.0)], [(1, "Ann")]),
    ],
    "employees_with_manager": [
        managers([], []),
        managers([(1, "Solo", None)], [("Solo", None)]),
        managers([(1, "A", None), (2, "B", None), (3, "C", 2)], [("A", None), ("B", None), ("C", "B")]),
        managers([(3, "Low", 2), (2, "Mid", 1), (1, "Top", None)], [("Low", "Mid"), ("Mid", "Top"), ("Top", None)]),
        managers([(1, "Sam", None), (2, "Sam", 1)], [("Sam", None), ("Sam", "Sam")]),
    ],
    "running_total": [
        running([], []),
        running([("c1", "2026-02-01", 8.0)], [("c1", "2026-02-01", 8.0, 8.0)]),
        running([("c1", "2026-01-01", 10.0), ("c1", "2026-01-01", 20.0), ("c1", "2026-01-02", 5.0)],
                [("c1", "2026-01-01", 10.0, 30.0), ("c1", "2026-01-01", 20.0, 30.0), ("c1", "2026-01-02", 5.0, 35.0)]),
        running([("c1", "2026-01-02", -4.0), ("c1", "2025-12-31", 10.0), ("c1", "2026-01-10", 1.0), ("c2", "2026-01-05", 2.0)],
                [("c1", "2025-12-31", 10.0, 10.0), ("c1", "2026-01-02", -4.0, 6.0), ("c1", "2026-01-10", 1.0, 7.0), ("c2", "2026-01-05", 2.0, 2.0)]),
    ],
    "top_n_per_group": [
        top_n([], [], args=(3,)),
        top_n([("A", "x", 5.0), ("A", "y", 5.0), ("A", "z", 4.0)], [("A", "x", 5.0, 1), ("A", "y", 5.0, 1)], args=(1,)),
        top_n([("A", "x", 9.0), ("B", "y", 1.0)], [("A", "x", 9.0, 1), ("B", "y", 1.0, 1)], args=(5,)),
        top_n([("A", "a", 30.0), ("A", "b", 30.0), ("A", "c", 20.0), ("A", "d", 10.0), ("A", "e", 5.0)],
              [("A", "a", 30.0, 1), ("A", "b", 30.0, 1), ("A", "c", 20.0, 2), ("A", "d", 10.0, 3)], args=(3,)),
    ],
    "delta_from_previous": [
        delta([], []),
        delta([("S", 5, 1.0)], [("S", 5, 1.0, None, None)]),
        delta([("S", 30, 7.0), ("S", 10, 7.0), ("S", 20, 4.0)], [("S", 10, 7.0, None, None), ("S", 20, 4.0, 7.0, -3.0), ("S", 30, 7.0, 4.0, 3.0)]),
        delta([("A", 1, 1.0), ("B", 2, 100.0), ("A", 3, 2.0)], [("A", 1, 1.0, None, None), ("A", 3, 2.0, 1.0, 1.0), ("B", 2, 100.0, None, None)]),
    ],
    "latest_per_key": [
        latest([], []),
        latest([(1, 9, "old", "2025-12-31 23:59:59"), (1, 1, "new", "2026-01-01 00:00:00")], [(1, 1, "new", "2026-01-01 00:00:00")]),
        latest([(1, 3, "c", "2026-01-01 10:00:00"), (1, 1, "a", "2026-01-01 10:00:00"), (1, 2, "b", "2026-01-01 10:00:00")],
               [(1, 3, "c", "2026-01-01 10:00:00")]),
        latest([(1, 1, "a", "2026-01-01 10:00:00"), (2, 1, "b", "2026-01-01 10:00:00"), (3, 1, "c", "2020-01-01 00:00:00")],
               [(1, 1, "a", "2026-01-01 10:00:00"), (2, 1, "b", "2026-01-01 10:00:00"), (3, 1, "c", "2020-01-01 00:00:00")]),
    ],
    "longest_login_streak": [
        streak([], []),
        streak([(1, "2024-05-01"), (1, "2024-05-01"), (1, "2024-05-01")], [(1, 1)]),
        streak([(1, "2023-12-31"), (1, "2024-01-01"), (2, "2024-02-28"), (2, "2024-02-29"), (2, "2024-03-01")], [(1, 2), (2, 3)]),
        streak([(1, "2024-05-13"), (1, "2024-05-02"), (1, "2024-05-11"), (1, "2024-05-01"), (1, "2024-05-12")], [(1, 3)]),
    ],
    "sessionize": [
        sessions([], [], args=(30,)),
        sessions([(1, at("09:20")), (1, at("09:00")), (1, at("09:10"))], [(1, 1, at("09:00"), at("09:20"), 3)], args=(10,)),
        sessions([(1, at("09:00")), (1, at("09:11"))], [(1, 1, at("09:00"), at("09:00"), 1), (1, 2, at("09:11"), at("09:11"), 1)], args=(10,)),
        sessions([(1, at("23:50")), (1, at("00:05", "02"))], [(1, 1, at("23:50"), at("00:05", "02"), 2)], args=(30,)),
        sessions([(1, at("09:00")), (1, at("09:00", "02")), (2, at("09:00", "02"))],
                 [(1, 1, at("09:00"), at("09:00"), 1), (1, 2, at("09:00", "02"), at("09:00", "02"), 1),
                  (2, 1, at("09:00", "02"), at("09:00", "02"), 1)], args=(30,)),
    ],
    "pct_of_total": [
        pct([("x", 7.0)], [("x", 7.0, 100.0)]),
        pct([("a", 2.0), ("a", 1.0)], [("a", 2.0, 66.7), ("a", 1.0, 33.3)]),
        pct([("a", 0.0), ("b", 5.0)], [("a", 0.0, 0.0), ("b", 5.0, 100.0)]),
    ],
    "dedup_null_safe": [
        dedup([], []),
        dedup([("d", "e", None), ("d", "f", None)], []),
        dedup([("d", "e", None), ("d", "e", -7.0), ("d", "e", -2.0)], [("d", "e", -2.0)]),
        dedup([("d1", "e", 1.0), ("d2", "e", 2.0), ("d1", "f", 0.0), ("d1", "f", None)], [("d1", "e", 1.0), ("d2", "e", 2.0), ("d1", "f", 0.0)]),
    ],
    "zoh_interval_join": [
        zoh([("S1", 10, 1)], [("S1", "before", 0, 9), ("S1", "touch", 0, 10), ("S1", "after", 99, 100)],
            [("touch", 10, None, 1), ("after", 10, None, 1)]),
        zoh([("S1", 0, 1), ("S1", 100, 2)], [("S1", "inside", 40, 50)], [("inside", 0, 100, 1)]),
        zoh([("S1", 20, 2), ("S1", 0, 1), ("S2", 5, 9), ("S2", 15, 8)], [("S1", "A", 10, 12), ("S2", "B", 10, 12)],
            [("A", 0, 20, 1), ("B", 5, 15, 9)]),
        zoh([("S1", 0, 1)], [], []),
    ],
    "scd2_as_of": [
        scd2([], [(1, "free", "2024-01-01", None)], []),
        scd2([(1, 1, "2024-01-01")], [], [(1, 1, "2024-01-01", None)]),
        scd2([(1, 1, "2023-12-31"), (2, 1, "2024-01-01"), (3, 1, "2024-01-31"), (4, 1, "2024-02-01")],
             [(1, "a", "2024-01-01", "2024-02-01"), (1, "b", "2024-02-01", None)],
             [(1, 1, "2023-12-31", None), (2, 1, "2024-01-01", "a"), (3, 1, "2024-01-31", "a"), (4, 1, "2024-02-01", "b")]),
        scd2([(1, 1, "2024-03-01"), (2, 2, "2024-03-01")], [(2, "x", "2024-01-01", None), (1, "y", "2024-01-01", "2024-02-01")],
             [(1, 1, "2024-03-01", None), (2, 2, "2024-03-01", "x")]),
    ],
    "moving_avg3": [
        moving([], []),
        moving([(1, 5.0)], [(1, 5.0, 5.0)]),
        moving([(20, 3.0), (5, 9.0)], [(5, 9.0, 9.0), (20, 3.0, 6.0)]),
        moving([(1, -3.0), (10, 3.0), (100, 6.0), (1000, 0.0), (10000, 9.0)],
               [(1, -3.0, -3.0), (10, 3.0, 0.0), (100, 6.0, 2.0), (1000, 0.0, 3.0), (10000, 9.0, 5.0)]),
    ],
    "explode_tags": [
        tags([], []),
        tags([(1, None), (2, [])], [(1, None), (2, None)]),
        tags([(1, ["a", "a"]), (2, ["z"])], [(1, "a"), (1, "a"), (2, "z")]),
        tags([(1, ["c", "b", "a", "d"])], [(1, "a"), (1, "b"), (1, "c"), (1, "d")]),
    ],
    "tag_summary": [
        summary([], []),
        summary([(1, "x"), (1, "x"), (1, "x")], [(1, ["x"], 1)]),
        summary([(1, "d"), (1, "a"), (1, "c"), (1, "b"), (2, "d"), (1, "a")], [(1, ["a", "b", "c", "d"], 4), (2, ["d"], 1)]),
    ],
    "parse_json_events": [
        json_events([], []),
        json_events([(1, ""), (2, "{broken"), (3, None)], [(1, None, None, None), (2, None, None, None), (3, None, None, None)]),
        json_events([(9, '{"user":"z","amount":0.0,"items":[{"sku":"A","qty":5}]}')], [(9, "z", 0.0, 5)]),
        json_events([(1, '{"items":[{"sku":"A","qty":1},{"sku":"A","qty":1},{"sku":"C","qty":10}],"amount":7.25,"user":"u9"}')], [(1, "u9", 7.25, 12)]),
    ],
    "struct_flatten": [
        flatten([], []),
        flatten([(1, ("X", None))], [(1, "X", None, None)]),
        flatten([(1, (None, (0.0, -180.0))), (2, None)], [(1, None, 0.0, -180.0), (2, None, None, None)]),
    ],
    "map_lookup": [
        attrs([], []),
        attrs([(1, {"Color": "red", "weight": "3"})], [(1, "none", None)]),
        attrs([(1, {"size": "-7", "color": ""}), (2, {"size": ""}), (3, {"size": "4a"})], [(1, "", -7), (2, "none", None), (3, "none", None)]),
        attrs([(1, {"size": "0"}), (2, None)], [(1, "none", 0), (2, "none", None)]),
    ],
}


# ---------------------------------------------------------------- extra behaviour checks (problems that test a plan instead of a table)
def _fewer(spark, fn):
    for parts, n in ((8, 3), (8, 1), (5, 4)):
        out = fn(spark.range(0, 100, 1, parts), n)
        if out.rdd.getNumPartitions() != n or "Exchange" in plan_text(out):
            return False, f"from {parts} partitions to {n}: expected {n} partitions and no Exchange"
        if sorted(r[0] for r in out.collect()) != list(range(100)):
            return False, f"from {parts} partitions to {n}: rows were lost or repeated"
    return True, ""


def _keys(spark, fn):
    df = spark.range(0, 500).withColumn("key", F.col("id") % 7)
    for n in (1, 5, 10):
        out = fn(df, n)
        if out.rdd.getNumPartitions() != n:
            return False, f"n={n}: got {out.rdd.getNumPartitions()} partitions"
        seen = out.rdd.mapPartitionsWithIndex(lambda i, rows: iter([(r["key"], i) for r in rows])).distinct().collect()
        if len(seen) != 7 or out.count() != 500:
            return False, f"n={n}: a key is split over partitions, or rows were lost"
    return True, ""


def _labels(spark, fn):
    got = sorted(tuple(r) for r in fn(spark.createDataFrame([("",), ("abcd",), ("abcde",), ("Bo",), ("Bo",)], "name string")).collect())
    want = [("", "short"), ("Bo", "short"), ("Bo", "short"), ("abcd", "short"), ("abcde", "long")]
    return (True, "") if got == want else (False, f"4 characters is short, 5 is long: got {got}")


def _approx(spark, fn):
    for distinct in (500, 40000):
        v = fn(spark.range(0, 100000).select((F.col("id") % distinct).alias("user_id"))).collect()[0][0]
        if abs(v - distinct) / distinct > 0.02:
            return False, f"with {distinct} distinct users you got {v}, more than 2% away"
    return True, ""


def _broadcast(spark, fn):
    big = spark.createDataFrame([(1, 1), (1, 2), (3, 3), (None, 4)], "id long, v long")
    small = spark.createDataFrame([(1, "one"), (2, "two")], "id long, label string")
    got = sorted(tuple(r) for r in fn(big, small).collect())
    return (True, "") if got == [(1, 1, "one"), (1, 2, "one")] else (False, f"repeated and unmatched ids: got {got}")


CHECKS = {"fewer_partitions": _fewer, "partition_by_key": _keys, "label_length": _labels, "approx_distinct_users": _approx,
          "join_with_broadcast": _broadcast}


def extend(problems):
    """Add the extra cases and checks to the problems that have them."""
    for p in problems:
        p.cases = p.cases + EXTRA.get(p.name, [])
        first, more = p.check, CHECKS.get(p.name)
        if first and more:
            def both(spark, fn, first=first, more=more):
                ok, msg = first(spark, fn)
                return more(spark, fn) if ok else (ok, msg)
            p.check = both
