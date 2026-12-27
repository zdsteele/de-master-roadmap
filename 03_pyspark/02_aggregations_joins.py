"""02 Aggregations & joins (7 problems).  Run:  ./run.ps1 02_aggregations_joins.py [name]
Each function's docstring is its problem statement.
"""
from pyspark.sql import functions as F  # noqa: F401

from harness_spark import P, case, plan_text, run


def revenue_by_region(df):
    """Revenue by Region · Easy
    Input. `orders(order_id long, region string, amount double, status string)`
    Output. `region`, `orders`, `revenue`, `avg_amount`
    Task. Consider only `status = 'paid'`. Per region: `orders` = number of paid order rows,
        `revenue` = sum of amount, `avg_amount` = average of the non-null amounts. Keep only regions
        with `revenue >= 100`.
    Example. US has paid amounts 100.0 and 50.5 → `("US", 2, 150.5, 75.25)`. EU's paid total is 70 →
        not returned. A paid JP order with a NULL amount still counts as an order.
    """
    raise NotImplementedError


def customers_without_orders(customers, orders):
    """Customers Without Orders · Medium
    Input. `customers(id long, name string)`, `orders(order_id long, customer_id long)` —
        `customer_id` can be NULL.
    Output. `id`, `name`
    Task. Customers that have never placed an order.
    Example. customers Ann(1), Bo(2), Cy(3); orders belong to 1, 1, 3 and one with a NULL customer →
        only `(2, "Bo")`.
    """
    raise NotImplementedError


def orders_with_customer(orders, customers):
    """Orders With Customer · Medium
    Input. `orders(id long, customer_id long, amount double)`, `customers(id long, name string,
        country string)` — both have a column called `id`.
    Output. `order_id`, `customer_name`, `country`, `amount`
    Task. Keep every order. If the customer isn't found, `customer_name` is `'UNKNOWN'` and
        `country` is NULL.
    Example. `(3, 99, 1.0)` with no customer 99 → `(3, "UNKNOWN", NULL, 1.0)`.
    """
    raise NotImplementedError


def pivot_status_counts(df):
    """Pivot Status Counts · Medium
    Input. `orders(region string, status string)`
    Output. `region`, `paid`, `refunded`, `cancelled`
    Task. One row per region with the number of orders in each of the three statuses (0 when none).
        Any other status is ignored, but its region still appears.
    Example. US: 2 paid, 1 refunded → `("US", 2, 1, 0)`. JP has one `paid` and one `other` → `("CA",
        1, 0, 0)`.
    """
    raise NotImplementedError


def customers_with_big_orders(customers, orders):
    """Customers With Big Orders · Medium
    Input. `customers(id long, name string)`, `orders(customer_id long, amount double)`
    Output. `id`, `name`
    Task. Customers with at least one order of `amount > 100`, each listed once.
    Example. Ann has orders 150 and 200 → appears once. Bo has 50 and exactly 100.0 → not returned.
        Cy has 100.01 → returned.
    """
    raise NotImplementedError


def employees_with_manager(df):
    """Employees With Manager · Medium
    Input. `employees(emp_id long, name string, manager_id long)`
    Output. `employee`, `manager` (the manager's name; NULL for someone with no manager)
    Example. `(2,"Ben",1)` where employee 1 is Aiko → `("Ben","Aiko")`; Aiko herself → `("Aiko",
        NULL)`.
    """
    raise NotImplementedError


def join_with_broadcast(big, small):
    """Join With Broadcast · Medium
    Input. `big(id long, v long)`, `small(id long, label string)`
    Output. `id`, `v`, `label` (inner join on id)
    Task. The test turns automatic broadcasting off and also checks that the physical plan contains
        a `BroadcastHashJoin`. Use `df.explain()` to see your plan.
    """
    raise NotImplementedError


def _check_broadcast(spark, fn):
    spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
    spark.conf.set("spark.sql.adaptive.enabled", "false")
    try:
        big = spark.createDataFrame([(i, i * 10) for i in range(50)], "id long, v long")
        small = spark.createDataFrame([(1, "one"), (2, "two")], "id long, label string")
        out = fn(big, small)
        if out.columns != ["id", "v", "label"]:
            return False, f"columns: expected ['id','v','label'], got {out.columns}"
        if sorted(tuple(r) for r in out.collect()) != [(1, 10, "one"), (2, 20, "two")]:
            return False, "wrong rows from the join"
        if "BroadcastHashJoin" not in plan_text(out):
            return False, "result is right but the plan has no BroadcastHashJoin - tell Spark which side to broadcast"
        return True, ""
    finally:
        spark.conf.unset("spark.sql.autoBroadcastJoinThreshold")
        spark.conf.unset("spark.sql.adaptive.enabled")


def problems():
    return [
        P("revenue_by_region", revenue_by_region, [case(
            [("order_id long, region string, amount double, status string",
              [(1, "US", 100.0, "paid"), (2, "US", 50.5, "paid"), (3, "US", 999.0, "refunded"), (4, "EU", 30.0, "paid"),
               (5, "EU", 40.0, "paid"), (6, "CA", 500.0, "paid"), (7, "CA", None, "paid")])],
            (["region", "orders", "revenue", "avg_amount"], [("US", 2, 150.5, 75.25), ("CA", 2, 500.0, 500.0)]))]),
        P("customers_without_orders", customers_without_orders, [case(
            [("id long, name string", [(1, "Ann"), (2, "Bo"), (3, "Cy")]),
             ("order_id long, customer_id long", [(10, 1), (11, 1), (12, 3), (13, None)])],
            (["id", "name"], [(2, "Bo")]))]),
        P("orders_with_customer", orders_with_customer, [case(
            [("id long, customer_id long, amount double", [(1, 10, 5.0), (2, 20, 7.5), (3, 99, 1.0)]),
             ("id long, name string, country string", [(10, "Ann", "US"), (20, "Bo", "CA")])],
            (["order_id", "customer_name", "country", "amount"],
             [(1, "Ann", "US", 5.0), (2, "Bo", "CA", 7.5), (3, "UNKNOWN", None, 1.0)]))]),
        P("pivot_status_counts", pivot_status_counts, [case(
            [("region string, status string", [("US", "paid"), ("US", "paid"), ("US", "refunded"), ("EU", "cancelled"),
                                               ("EU", "paid"), ("CA", "paid"), ("CA", "other")])],
            (["region", "paid", "refunded", "cancelled"], [("US", 2, 1, 0), ("EU", 1, 0, 1), ("CA", 1, 0, 0)]))]),
        P("customers_with_big_orders", customers_with_big_orders, [case(
            [("id long, name string", [(1, "Ann"), (2, "Bo"), (3, "Cy")]),
             ("customer_id long, amount double", [(1, 150.0), (1, 200.0), (2, 50.0), (3, 100.01), (2, 100.0)])],
            (["id", "name"], [(1, "Ann"), (3, "Cy")]))]),
        P("employees_with_manager", employees_with_manager, [case(
            [("emp_id long, name string, manager_id long", [(1, "Aiko", None), (2, "Ben", 1), (3, "Chie", 1), (4, "Dai", 3)])],
            (["employee", "manager"], [("Aiko", None), ("Ben", "Aiko"), ("Chie", "Aiko"), ("Dai", "Chie")]))]),
        P("join_with_broadcast", join_with_broadcast, check=_check_broadcast),
    ]


if __name__ == "__main__":
    run(problems())
