# 16 — Aggregations and window functions

## The kinds of grouping
📖 In the book: [p. 124–126](/books/spark_definitive_guide#page=124)

An aggregation turns many rows into one result per group. Spark offers: the **whole DataFrame**, **group by**, **window** (a result for every input row), and **grouping sets, rollup and cube** (several levels at once). Ask how exact you need to be: approximate answers are often far cheaper.

`df.count()` is an **action**. `count(col)` inside `select` or `agg` is a lazy **function**.

## Aggregation functions
📖 In the book: [p. 126–130](/books/spark_definitive_guide#page=126)

```python
df.select(count("StockCode"), countDistinct("StockCode"), approx_count_distinct("StockCode", 0.1))
df.select(min("Quantity"), max("Quantity"), sum("Quantity"), avg("Quantity"))
df.select(first("StockCode"), last("StockCode"))
```
- `count(*)` counts every row, including all-NULL ones. `count(col)` skips NULLs.
- `approx_count_distinct(col, rsd)` uses a small fixed amount of memory (HyperLogLog). `rsd` is the error you accept.
- `first` and `last` depend on the order rows happen to arrive in, so they are **not deterministic** after a shuffle.
- `sumDistinct` is now spelled `sum_distinct`.

`sum`, `min`, `max` imported from `pyspark.sql.functions` **hide Python's built-ins**. `import pyspark.sql.functions as F` avoids the trap.

## Statistics and collecting to lists
📖 In the book: [p. 130–132](/books/spark_definitive_guide#page=130)

`var_samp`/`stddev_samp` (the default for `variance`/`stddev`) versus `var_pop`/`stddev_pop`; `skewness`, `kurtosis`, `corr`, `covar_samp`, `covar_pop`.

```python
df.agg(collect_set("Country"), collect_list("Country"))
```
`collect_list` keeps duplicates. Neither guarantees an order, and a huge group must fit in one executor's memory.

## Group by
📖 Learning Spark: [p. 65–68](/books/learning_spark#page=89)

📖 In the book: [p. 132–134](/books/spark_definitive_guide#page=132)

Two steps: `groupBy` gives a grouped object, `agg` gives a DataFrame.

```python
df.groupBy("InvoiceNo", "CustomerId").count()
df.groupBy("InvoiceNo").agg(count("Quantity").alias("quan"), expr("stddev_pop(Quantity)"))
```

**Under the hood (worth knowing cold):** Spark first aggregates **inside each partition** (`partial_sum`), then shuffles only the partial results by key, then finishes. That is why `groupBy().agg()` is cheap on the network, while anything that needs every raw row together (`collect_list`, exact distinct) is not.

## Window functions
📖 Learning Spark: [p. 149–151](/books/learning_spark#page=173)

📖 In the book: [p. 134–137](/books/spark_definitive_guide#page=134)

A group by puts each row in one group. A window computes a value **for each row** from a **frame** of related rows. Three parts: partition, order, frame.

```python
w = (Window.partitionBy("CustomerId", "date").orderBy(F.desc("Quantity"))
     .rowsBetween(Window.unboundedPreceding, Window.currentRow))
running_max = F.max("Quantity").over(w)

r = Window.partitionBy("CustomerId", "date").orderBy(F.desc("Quantity"))   # no frame for ranking
df.select("CustomerId", "date", "Quantity",
          F.rank().over(r), F.dense_rank().over(r), F.row_number().over(r))
```
| | ties | after a tie |
|---|---|---|
| `row_number` | broken arbitrarily | 1, 2, 3 |
| `rank` | same number | 1, 1, 3 |
| `dense_rank` | same number | 1, 1, 2 |

The book applies `rank` to a window that has a `rowsBetween`; current Spark rejects that, so give ranking functions the window without a frame. `lag` and `lead` look at earlier and later rows. The default frame with an `orderBy` is `RANGE` up to the current row, which lumps ties together; say `rowsBetween` when you mean row by row. A window with no `partitionBy` moves **all rows into one partition**.

## Grouping sets, rollup, cube
📖 In the book: [p. 138–142](/books/spark_definitive_guide#page=138)

These produce totals at several levels. **Filter out NULLs in the key columns first**, because NULL is how the result marks "all". (The book writes `dfWithDate.drop()`; that drops nothing. It means `na.drop()`.)

```sql
SELECT CustomerId, StockCode, sum(Quantity) FROM dfNoNull
GROUP BY CustomerId, StockCode GROUPING SETS ((CustomerId, StockCode), ())
```
```python
dfNoNull.rollup("Date", "Country").agg(F.sum("Quantity"))   # (date, country), (date), grand total
dfNoNull.cube("Date", "Country").agg(F.sum("Quantity"))     # every combination, including (country)
```
`grouping_id()` tells which level each output row is: 0 the most detailed, the highest number the grand total.

## Pivot
📖 In the book: [p. 142–143](/books/spark_definitive_guide#page=142)

```python
dfWithDate.groupBy("date").pivot("Country").sum()      # one column per country and measure
```
Pivot needs a **low-cardinality** column. Pass the values (`pivot("Country", ["USA", "Japan"])`) to fix the columns and save Spark a pass to find them.

## User-defined aggregate functions
📖 In the book: [p. 143–144](/books/spark_definitive_guide#page=143)

The book's way is a Scala or Java class with `initialize`, `update`, `merge` and `evaluate` over a buffer; `update` runs per row, `merge` combines partial results from different partitions.

**Since the book:** that class is deprecated in favour of the `Aggregator` API, and in Python you write grouped pandas UDFs or `applyInPandas`.

## Questions
1. `count(*)` gives 100 and `count(email)` gives 90. What does that tell you?
2. Why does a `sum` per key shuffle little data but `collect_list` per key a lot?
3. For salaries 100, 100, 90, what do `rank`, `dense_rank` and `row_number` give?
4. Why must NULL keys be removed before a rollup?

## Answers
1. Ten rows have a NULL email.
2. Sum is partially aggregated in each partition first, so only one number per key per partition moves. `collect_list` has to move every value.
3. rank 1, 1, 3. dense_rank 1, 1, 2. row_number 1, 2, 3, with the tie broken arbitrarily.
4. Rollup marks a subtotal with NULL, so real NULLs cannot be told apart from totals (unless you check `grouping_id`).
