"""05 Performance & reading plans (5 problems).  Run:  ./run.ps1 05_performance_and_plans.py [name]
Each function's docstring is its problem statement.  These tests check BEHAVIOUR (partition counts, the physical plan), not just values.
Tip while solving: df.explain("formatted") and df.rdd.getNumPartitions().
"""
import shutil

from pyspark.sql import functions as F  # noqa: F401

from harness_spark import P, plan_text, run


def fewer_partitions(df, n):
    """Fewer Partitions · Easy
    Task. The input has 8 partitions. Return the same data in exactly `n` (smaller) partitions
        without a full shuffle — the plan must contain no `Exchange`.
    """
    raise NotImplementedError


def partition_by_key(df, n):
    """Partition By Key · Medium
    Input. `df(id long, key long)` with 7 distinct keys.
    Task. Return the data in exactly `n` partitions such that all rows with the same `key` sit in
        the same partition (the test inspects every partition).
    """
    raise NotImplementedError


def label_length(df):
    """Label Length · Easy
    Input. `people(name string)`
    Output. `name`, `size` — `'short'` if the name has fewer than 5 characters, else `'long'`.
    Task. The test inspects the physical plan and fails if Python code runs row by row (a UDF).
    """
    raise NotImplementedError


def lookup_by_id(spark, path):
    """Lookup By Id (pushdown) · Medium
    Input. A Parquet dataset at `path` with columns `id`, `name`, `junk`.
    Output. columns `id`, `name` for the row where `id = 42`.
    Task. The plan must show the filter pushed down into the scan (`PushedFilters` contains
        `EqualTo(id,42)`) and the scan must not read the `junk` column (`ReadSchema`). Read the scan
        node in `explain()`.
    """
    raise NotImplementedError


def approx_distinct_users(df):
    """Approximate Distinct Users · Medium
    Input. `events(user_id long)` — 200,000 rows, 10,000 distinct users.
    Output. a one-row DataFrame with the column `approx_users`, within 2% of the true distinct
        count.
    Task. Use the approximate algorithm, and look at its accuracy parameter.
    """
    raise NotImplementedError


def _check_fewer(spark, fn):
    df = spark.range(0, 1000, 1, 8)
    out = fn(df, 2)
    n = out.rdd.getNumPartitions()
    if n != 2:
        return False, f"expected 2 partitions, got {n}"
    if out.count() != 1000:
        return False, "rows were lost"
    if "Exchange" in plan_text(out):
        return False, "plan contains an Exchange (full shuffle) - reduce partitions without shuffling"
    return True, ""


def _check_keys(spark, fn):
    df = spark.range(0, 500).withColumn("key", F.col("id") % 7)
    out = fn(df, 3)
    if out.rdd.getNumPartitions() != 3:
        return False, f"expected 3 partitions, got {out.rdd.getNumPartitions()}"
    seen = out.rdd.mapPartitionsWithIndex(lambda i, rows: iter([(r["key"], i) for r in rows])).distinct().collect()
    per_key = {}
    for k, i in seen:
        per_key.setdefault(k, set()).add(i)
    split = sorted(k for k, s in per_key.items() if len(s) > 1)
    if split:
        return False, f"keys {split} are spread over several partitions"
    if out.count() != 500:
        return False, "rows were lost"
    return True, ""


def _check_no_udf(spark, fn):
    df = spark.createDataFrame([("Ada",), ("Plato",), ("Turing",), ("Bo",)], "name string")
    out = fn(df)
    if out.columns != ["name", "size"]:
        return False, f"columns: expected ['name','size'], got {out.columns}"
    if sorted(tuple(r) for r in out.collect()) != [("Ada", "short"), ("Bo", "short"), ("Plato", "long"), ("Turing", "long")]:
        return False, "wrong values"
    plan = plan_text(out)
    if "PythonUDF" in plan or "BatchEvalPython" in plan or "ArrowEvalPython" in plan:
        return False, "the plan runs Python code row by row (UDF) - use built-in functions"
    return True, ""


def _check_pushdown(spark, fn):
    path = "/tmp/pyspark_practice_pushdown.parquet"
    shutil.rmtree(path, ignore_errors=True)
    spark.range(1000).withColumn("name", F.concat(F.lit("n"), F.col("id").cast("string"))).withColumn("junk", F.rand(1)) \
        .write.mode("overwrite").parquet(path)
    out = fn(spark, path)
    if out.columns != ["id", "name"]:
        return False, f"columns: expected ['id','name'], got {out.columns}"
    rows = [tuple(r) for r in out.collect()]
    if rows != [(42, "n42")]:
        return False, f"expected [(42, 'n42')], got {rows[:3]}"
    plan = plan_text(out)
    if "EqualTo(id,42)" not in plan.replace(" ", ""):
        return False, "filter was not pushed down into the parquet scan (see PushedFilters in explain)"
    if "junk" in plan.split("ReadSchema")[-1].split("\n")[0]:
        return False, "the scan still reads column 'junk' - prune columns"
    return True, ""


def _check_approx(spark, fn):
    df = spark.range(0, 200000).select((F.col("id") % 10000).alias("user_id"))
    out = fn(df)
    if out.columns != ["approx_users"]:
        return False, f"columns: expected ['approx_users'], got {out.columns}"
    v = out.collect()[0][0]
    if abs(v - 10000) / 10000 > 0.02:
        return False, f"{v} is more than 2% away from 10000 (try tightening the error parameter)"
    return True, ""


def problems():
    return [
        P("fewer_partitions", fewer_partitions, check=_check_fewer),
        P("partition_by_key", partition_by_key, check=_check_keys),
        P("label_length", label_length, check=_check_no_udf),
        P("lookup_by_id", lookup_by_id, check=_check_pushdown),
        P("approx_distinct_users", approx_distinct_users, check=_check_approx),
    ]


if __name__ == "__main__":
    run(problems())
