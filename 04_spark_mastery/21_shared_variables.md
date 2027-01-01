# 21 — Broadcast variables and accumulators

## Why they exist
📖 In the book: [p. 244–245](/books/spark_definitive_guide#page=244)

📖 Course slides: [RDDs and shared variables, p. 58–65](/books/slides_rdd#page=58)

A variable used inside your function is shipped **with every task**, deserialized each time, and sent again for every job. For something large that is wasteful. Spark has two shared variables: **broadcast** (read-only, sent once) and **accumulator** (write-only from tasks, read by the driver).

## Broadcast variables
📖 In the book: [p. 244–246](/books/spark_definitive_guide#page=244)

```python
supplemental = {"Spark": 1000, "Definitive": 200, "Big": -300, "Simple": 100}
bc = spark.sparkContext.broadcast(supplemental)
words.map(lambda w: (w, bc.value.get(w, 0)))
```
It is immutable, copied lazily to each executor the first time it is needed, and cached there. Use it in RDD functions or UDFs. `bc.unpersist()` frees the executor copies, `bc.destroy()` removes it for good.

Do not confuse it with a **broadcast join**, which is the same idea applied by Spark to a small table. For a lookup against a table, a join is usually better than a broadcast dictionary plus a UDF.

## Accumulators
📖 In the book: [p. 246–249](/books/spark_definitive_guide#page=246)

A counter that tasks add to and the driver reads, through an associative and commutative operation.

```python
accChina = spark.sparkContext.accumulator(0)
def count_china(row):
    if row["DEST_COUNTRY_NAME"] == "China" or row["ORIGIN_COUNTRY_NAME"] == "China":
        accChina.add(row["count"])
flights.foreach(count_china)
accChina.value
```
The rules that bite:

- Updates inside an **action** (`foreach`) are applied **exactly once** per task, even if the task is retried.
- Updates inside a **transformation** (`map`) can be applied **more than once** (retries, speculation, recomputation of an uncached RDD). Use those only for debugging.
- Nothing is counted until an action runs.
- Tasks cannot read the total.

Named accumulators (Scala: `sc.longAccumulator("China")`) show up in the Spark UI.

## Custom accumulators
📖 In the book: [p. 250–251](/books/spark_definitive_guide#page=250)

In Scala, extend `AccumulatorV2` (`reset`, `add`, `merge`, `value`, `copy`, `isZero`). In Python, subclass `AccumulatorParam` with `zero` and `addInPlace`.

**Since the book:** for counting bad rows in DataFrames, `df.observe(...)` gives metrics without a second pass.

## Lab
`./run.ps1 21`. The plain Python counter stays 0 on the driver: each task changed its own copy. The accumulator inside `map` reads 0 before any action, 3 after one, and 6 after a second, because the `map` ran again. The last part shows `BroadcastHashJoin` in the plan.

## Questions
1. A lookup dictionary of 200 MB is used in a UDF. What does broadcasting change?
2. You count bad records with an accumulator inside `map`, and the number is too high. Why?
3. You read `acc.value` right after a `map` and get 0. Why?

## Answers
1. It is sent once per executor and cached, instead of with every task.
2. The transformation ran more than once (a retry, or the RDD was recomputed).
3. `map` is lazy. Nothing runs until an action.
