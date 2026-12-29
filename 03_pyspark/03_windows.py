"""03 Window functions & the DE patterns (11 problems).  Run:  ./run.ps1 03_windows.py [name]
Each function's docstring is its problem statement.  Same patterns as the 02_sql set - do them in the DataFrame API.
"""
from pyspark.sql import Window  # noqa: F401
from pyspark.sql import functions as F  # noqa: F401

from harness_spark import P, case, run


def running_total(df):
    """Running Total · Easy
    Input. `payments(customer_id string, paid_at string 'yyyy-MM-dd', amount double)`
    Output. `customer_id`, `paid_at`, `amount`, `running_total` (cumulative sum of amount per
        customer ordered by `paid_at`)
        Payments by one customer on the same date share that date's final total.
    Example. c1 pays 10 (Jan 1), 20 (Jan 2), 5 (Jan 3) → running totals 10, 30, 35.
    """
    raise NotImplementedError


def top_n_per_group(df, n):
    """Top N Per Group · Medium
    Input. `sales(dept string, emp string, amount double)`, `n` int
    Output. `dept`, `emp`, `amount`, `rnk`
    Task. Keep rows whose dense rank by amount (highest = 1) within the department is ≤ n. Ties
        share a rank and are all kept.
    Example. n=2, dept A amounts 100, 90, 90, 10 → ranks 1, 2, 2 kept; the 10 (rank 3) is dropped.
    """
    raise NotImplementedError


def delta_from_previous(df):
    """Delta From Previous · Easy
    Input. `readings(sensor string, ts int, value double)`
    Output. `sensor`, `ts`, `value`, `prev_value`, `change` (`value - prev_value`)
    Task. Previous = the previous reading of the same sensor by `ts`. The first reading per sensor
        has NULL for both new columns.
    Example. S1: 10.0, 12.5 → second row `(…, 12.5, 10.0, 2.5)`.
    """
    raise NotImplementedError


def latest_per_key(df):
    """Latest Per Key · Medium
    Input. `updates(id long, ver int, val string, updated_at string 'yyyy-MM-dd HH:mm:ss')`
    Output. the same four columns.
    Task. One row per `id`: the one with the latest `updated_at`; if two share the same timestamp,
        the higher `ver`.
    Example. id 2 has `(5,"x")` and `(6,"y")` at the same time → keep `(6,"y")`.
    """
    raise NotImplementedError


def longest_login_streak(df):
    """Longest Login Streak · Hard
    Input. `logins(user_id long, login_date string 'yyyy-MM-dd')` — a user may log in several times
        a day.
    Output. `user_id`, `longest_streak` (the longest run of consecutive calendar days)
    Example. User 1 logs in May 1, 2, 3, 5, 6 (twice on the 6th) → 3. User 3: May 2–5 → 4.
    """
    raise NotImplementedError


def sessionize(df, gap_minutes):
    """Sessionize · Hard
    Input. `events(user_id long, event_ts string 'yyyy-MM-dd HH:mm:ss')`, `gap_minutes` int
    Output. `user_id`, `session_no` (1-based per user), `start_ts`, `end_ts` (keep them as the
        original strings), `n_events`
    Task. A new session starts when the gap to the user's previous event is strictly greater than
        `gap_minutes`.
    Example. gap 30: events at 08:00 and 08:30 → one session (gap = 30, not greater); 08:00 and
        08:31 → two sessions.
    """
    raise NotImplementedError


def pct_of_total(df):
    """Percent Of Total · Medium
    Input. `sales(region string, amount double)`
    Output. `region`, `amount`, `pct` — the row's share of the grand total as a percent rounded to 1
        decimal.
    Example. three equal rows → 33.3 each.
    """
    raise NotImplementedError


def dedup_null_safe(df):
    """Null-Safe Dedup · Hard
    Input. `raw(device string, event_id string, value double)` — duplicates per `(device,
        event_id)`, some copies have NULL value.
    Output. `device`, `event_id`, `value`
    Task. One row per `(device, event_id)` with the maximum non-null value. Drop a group only when
        every copy is NULL.
    Example. `("d1","e1")` has copies 5.0, NULL, 5.0 → `("d1","e1",5.0)`. `("d1","e2")` is all NULL
        → no row. (This is the production bug class from the lakehouse lab, ex04.)
    """
    raise NotImplementedError


def zoh_interval_join(readings, stages):
    """Zero-Order-Hold Interval Join · Hard
    Input. `readings(sensor_id string, ts int, value int)`, `stages(sensor_id string, name string,
        start_ts int, end_ts int)`
    Output. `stage`, `s`, `e`, `value`
    Task. Each reading "holds" its value until the sensor's next reading: interval `[s, e]` with `s
        = ts`, `e` = the next `ts` (NULL for the last reading, which holds forever). Return every
        (stage, interval) pair that overlaps, using inclusive boundaries: `s <= end_ts` and `e >=
        start_ts`.
    Example. Stage B has start = end = 25 (zero duration) and a reading arrives at exactly 25 → it
        matches the interval ending at 25 *and* the one starting at 25.
    """
    raise NotImplementedError


def scd2_as_of(orders, plans):
    """SCD2 As-Of Join · Hard
    Input. `orders(order_id long, customer_id long, order_date string)`, `plans(customer_id long,
        plan string, valid_from string, valid_to string)` — validity is half-open `[valid_from,
        valid_to)`, NULL `valid_to` = still current.
    Output. `order_id`, `customer_id`, `order_date`, `plan` — the plan active on the order date,
        NULL if the customer has no plan row.
    Example. Customer 2 was `basic` until 2024-04-01 and `pro` from that day. An order on 2024-04-01
        → `pro`.
    """
    raise NotImplementedError


def moving_avg3(df):
    """Moving Average · Medium
    Input. `daily(day int, v double)` (rows can arrive in any order)
    Output. `day`, `v`, `ma3` = average of `v` over the current row and up to the two rows before
        it, ordered by `day`.
    Example. v = 10, 20, 30, 40 → ma3 = 10, 15, 20, 30.
    """
    raise NotImplementedError


def problems():
    return [
        P("running_total", running_total, [case(
            [("customer_id string, paid_at string, amount double",
              [("c1", "2026-01-01", 10.0), ("c1", "2026-01-03", 5.0), ("c1", "2026-01-02", 20.0), ("c2", "2026-01-01", 7.0)])],
            (["customer_id", "paid_at", "amount", "running_total"],
             [("c1", "2026-01-01", 10.0, 10.0), ("c1", "2026-01-02", 20.0, 30.0), ("c1", "2026-01-03", 5.0, 35.0),
              ("c2", "2026-01-01", 7.0, 7.0)]))]),
        P("top_n_per_group", top_n_per_group, [case(
            [("dept string, emp string, amount double",
              [("A", "x", 100.0), ("A", "y", 90.0), ("A", "z", 90.0), ("A", "w", 10.0), ("B", "p", 5.0)])],
            (["dept", "emp", "amount", "rnk"],
             [("A", "x", 100.0, 1), ("A", "y", 90.0, 2), ("A", "z", 90.0, 2), ("B", "p", 5.0, 1)]), args=(2,))]),
        P("delta_from_previous", delta_from_previous, [case(
            [("sensor string, ts int, value double", [("S1", 1, 10.0), ("S1", 2, 12.5), ("S1", 3, 12.0), ("S2", 1, 5.0)])],
            (["sensor", "ts", "value", "prev_value", "change"],
             [("S1", 1, 10.0, None, None), ("S1", 2, 12.5, 10.0, 2.5), ("S1", 3, 12.0, 12.5, -0.5), ("S2", 1, 5.0, None, None)]))]),
        P("latest_per_key", latest_per_key, [case(
            [("id long, ver int, val string, updated_at string",
              [(1, 1, "a", "2026-01-01 10:00:00"), (1, 2, "b", "2026-01-02 10:00:00"),
               (2, 5, "x", "2026-01-01 09:00:00"), (2, 6, "y", "2026-01-01 09:00:00")])],
            (["id", "ver", "val", "updated_at"], [(1, 2, "b", "2026-01-02 10:00:00"), (2, 6, "y", "2026-01-01 09:00:00")]))]),
        P("longest_login_streak", longest_login_streak, [case(
            [("user_id long, login_date string",
              [(1, "2024-05-01"), (1, "2024-05-02"), (1, "2024-05-03"), (1, "2024-05-05"), (1, "2024-05-06"), (1, "2024-05-06"),
               (2, "2024-05-01"), (2, "2024-05-03"), (3, "2024-05-02"), (3, "2024-05-03"), (3, "2024-05-04"), (3, "2024-05-05"),
               (4, "2024-05-04")])],
            (["user_id", "longest_streak"], [(1, 3), (2, 1), (3, 4), (4, 1)]))]),
        P("sessionize", sessionize, [case(
            [("user_id long, event_ts string",
              [(1, "2024-05-01 09:00:00"), (1, "2024-05-01 09:10:00"), (1, "2024-05-01 09:25:00"), (1, "2024-05-01 10:30:00"),
               (1, "2024-05-01 10:35:00"), (2, "2024-05-01 08:00:00"), (2, "2024-05-01 08:31:00"), (2, "2024-05-01 08:50:00"),
               (3, "2024-05-01 08:00:00"), (3, "2024-05-01 08:30:00")])],
            (["user_id", "session_no", "start_ts", "end_ts", "n_events"],
             [(1, 1, "2024-05-01 09:00:00", "2024-05-01 09:25:00", 3), (1, 2, "2024-05-01 10:30:00", "2024-05-01 10:35:00", 2),
              (2, 1, "2024-05-01 08:00:00", "2024-05-01 08:00:00", 1), (2, 2, "2024-05-01 08:31:00", "2024-05-01 08:50:00", 2),
              (3, 1, "2024-05-01 08:00:00", "2024-05-01 08:30:00", 2)]), args=(30,))]),
        P("pct_of_total", pct_of_total, [
            case([("region string, amount double", [("US", 50.0), ("EU", 30.0), ("CA", 20.0)])],
                 (["region", "amount", "pct"], [("US", 50.0, 50.0), ("EU", 30.0, 30.0), ("CA", 20.0, 20.0)])),
            case([("region string, amount double", [("a", 1.0), ("b", 1.0), ("c", 1.0)])],
                 (["region", "amount", "pct"], [("a", 1.0, 33.3), ("b", 1.0, 33.3), ("c", 1.0, 33.3)]))]),
        P("dedup_null_safe", dedup_null_safe, [case(
            [("device string, event_id string, value double",
              [("d1", "e1", 5.0), ("d1", "e1", None), ("d1", "e1", 5.0), ("d1", "e2", None), ("d1", "e2", None),
               ("d2", "e1", 7.0), ("d2", "e1", 7.0), ("d2", "e3", 3.0), ("d2", "e3", 4.0)])],
            (["device", "event_id", "value"], [("d1", "e1", 5.0), ("d2", "e1", 7.0), ("d2", "e3", 4.0)]))]),
        P("zoh_interval_join", zoh_interval_join, [case(
            [("sensor_id string, ts int, value int", [("S1", 0, 10), ("S1", 10, 20), ("S1", 25, 30), ("S1", 40, 15)]),
             ("sensor_id string, name string, start_ts int, end_ts int", [("S1", "A", 5, 12), ("S1", "B", 25, 25), ("S1", "C", 40, 50)])],
            (["stage", "s", "e", "value"],
             [("A", 0, 10, 10), ("A", 10, 25, 20), ("B", 10, 25, 20), ("B", 25, 40, 30), ("C", 25, 40, 30), ("C", 40, None, 15)]))]),
        P("scd2_as_of", scd2_as_of, [case(
            [("order_id long, customer_id long, order_date string",
              [(1, 1, "2024-01-10"), (2, 1, "2024-02-11"), (3, 2, "2024-02-15"), (10, 2, "2024-04-10"), (11, 2, "2024-04-01"),
               (12, 3, "2024-01-01")]),
             ("customer_id long, plan string, valid_from string, valid_to string",
              [(1, "free", "2024-01-01", "2024-02-01"), (1, "pro", "2024-02-01", None), (2, "basic", "2024-01-20", "2024-04-01"),
               (2, "pro", "2024-04-01", None)])],
            (["order_id", "customer_id", "order_date", "plan"],
             [(1, 1, "2024-01-10", "free"), (2, 1, "2024-02-11", "pro"), (3, 2, "2024-02-15", "basic"), (10, 2, "2024-04-10", "pro"),
              (11, 2, "2024-04-01", "pro"), (12, 3, "2024-01-01", None)]))]),
        P("moving_avg3", moving_avg3, [case(
            [("day int, v double", [(3, 30.0), (1, 10.0), (4, 40.0), (2, 20.0)])],
            (["day", "v", "ma3"], [(1, 10.0, 10.0), (2, 20.0, 15.0), (3, 30.0, 20.0), (4, 40.0, 30.0)]))]),
    ]


if __name__ == "__main__":
    run(problems())
