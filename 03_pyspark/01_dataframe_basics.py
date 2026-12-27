"""01 DataFrame basics (6 problems).  Run:  ./run.ps1 01_dataframe_basics.py [name]
Each function's docstring is its problem statement.  Your function receives DataFrame(s) and returns a DataFrame with EXACTLY the
columns named in the statement.  NOTE: Spark 4 runs with ANSI mode ON by default (bad casts raise errors, not NULL).
"""
import datetime as dt

from pyspark.sql import functions as F  # noqa: F401  (you will want this)

from harness_spark import P, case, run


def select_and_rename(df):
    """Select and Rename · Easy
    Input. `people(id long, first_name string, last_name string, age int)`
    Output. `id`, `full_name`, `age_next_year`
    Task. `full_name` is first and last name joined by a single space; if `last_name` is NULL, just
        the first name. `age_next_year` = age + 1.
    Example. `(1,"Ada","Lovelace",36)` → `(1,"Ada Lovelace",37)`; `(3,"Plato",NULL,50)` →
        `(3,"Plato",51)`.
    """
    raise NotImplementedError


def filter_not_eu(df):
    """Filter Without Losing NULLs · Easy
    Input. `orders(order_id long, status string, amount double, region string)`
    Output. the same four columns.
    Task. Keep orders with `amount > 50` that are not from region `'EU'`. Orders whose region is
        unknown (NULL) are *not* from the EU, so they stay.
    Example. `(3,"paid",80.0,NULL)` stays; `(2,"paid",70.0,"EU")` goes; `(6,"paid",50.0,"CA")` goes
        (50 is not > 50).
    """
    raise NotImplementedError


def tier_customers(df):
    """Tier Customers · Easy
    Input. `customers(id long, spend double)`
    Output. `id`, `spend`, `tier`
    Task. `tier`: `'unknown'` if spend is NULL; `'gold'` if ≥ 1000; `'silver'` if ≥ 500; otherwise
        `'bronze'`.
    Example. 1000.0 → gold; 999.99 → silver; NULL → unknown.
    """
    raise NotImplementedError


def clean_emails(df):
    """Clean Emails · Easy
    Input. `users(id long, email string)`
    Output. `id`, `email_clean`, `domain`
    Task. `email_clean` = email trimmed and lower-cased. `domain` = the text after the `@`. Drop
        users whose email is NULL or (after cleaning) has no `@`.
    Example. `"  Ada@Example.COM "` → `("ada@example.com", "example.com")`; `"not-an-email"` and `"
        "` and NULL are dropped.
    """
    raise NotImplementedError


def days_to_ship(df):
    """Days to Ship · Medium
    Input. `shipments(id long, ordered string 'yyyy-MM-dd', shipped string 'yyyy-MM-dd' or NULL)`
    Output. `id`, `days`, `order_month`, `is_weekend_order`
    Task. `days` = whole days from `ordered` to `shipped` (NULL if not shipped yet); `order_month` =
        1–12 of the order date; `is_weekend_order` = true if the order date is a Saturday or Sunday.
    Example. `(2,"2026-03-07","2026-03-08")` → `(2, 1, 3, True)` (7 March 2026 is a Saturday).
    """
    raise NotImplementedError


def null_report(df):
    """Null Report · Medium
    Input. `readings(device string, temp double, hum double)` — any number of rows.
    Output. one row per column of the input: `column_name`, `null_count`, `null_pct` (percent of all
        rows that are NULL, rounded to 2 decimals).
    Example. 4 rows where `temp` is NULL twice → `("temp", 2, 50.0)`.
    Edge cases. a column with no NULLs → count 0, pct 0.0.
    """
    raise NotImplementedError


def problems():
    return [
        P("select_and_rename", select_and_rename, [case(
            [("id long, first_name string, last_name string, age int",
              [(1, "Ada", "Lovelace", 36), (2, "Alan", "Turing", 41), (3, "Plato", None, 50)])],
            (["id", "full_name", "age_next_year"], [(1, "Ada Lovelace", 37), (2, "Alan Turing", 42), (3, "Plato", 51)]))]),
        P("filter_not_eu", filter_not_eu, [case(
            [("order_id long, status string, amount double, region string",
              [(1, "paid", 100.0, "US"), (2, "paid", 70.0, "EU"), (3, "paid", 80.0, None), (4, "paid", 20.0, "US"),
               (5, "refunded", 90.0, "CA"), (6, "paid", 50.0, "CA")])],
            (["order_id", "status", "amount", "region"],
             [(1, "paid", 100.0, "US"), (3, "paid", 80.0, None), (5, "refunded", 90.0, "CA")]))]),
        P("tier_customers", tier_customers, [case(
            [("id long, spend double", [(1, 1500.0), (2, 1000.0), (3, 999.99), (4, 500.0), (5, 100.0), (6, None)])],
            (["id", "spend", "tier"], [(1, 1500.0, "gold"), (2, 1000.0, "gold"), (3, 999.99, "silver"), (4, 500.0, "silver"),
                                       (5, 100.0, "bronze"), (6, None, "unknown")]))]),
        P("clean_emails", clean_emails, [case(
            [("id long, email string", [(1, "  Ada@Example.COM "), (2, "bob@test.org"), (3, None), (4, "not-an-email"),
                                        (5, "   "), (6, "CARL@Test.Org")])],
            (["id", "email_clean", "domain"], [(1, "ada@example.com", "example.com"), (2, "bob@test.org", "test.org"),
                                               (6, "carl@test.org", "test.org")]))]),
        P("days_to_ship", days_to_ship, [case(
            [("id long, ordered string, shipped string",
              [(1, "2026-01-02", "2026-01-05"), (2, "2026-03-07", "2026-03-08"), (3, "2026-02-10", None)])],
            (["id", "days", "order_month", "is_weekend_order"], [(1, 3, 1, False), (2, 1, 3, True), (3, None, 2, False)]))]),
        P("null_report", null_report, [case(
            [("device string, temp double, hum double",
              [("a", 1.0, None), ("b", None, None), (None, 3.0, None), ("d", None, 5.0)])],
            (["column_name", "null_count", "null_pct"], [("device", 1, 25.0), ("temp", 2, 50.0), ("hum", 3, 75.0)]))]),
    ]


if __name__ == "__main__":
    run(problems())
