# 01 — Architecture and the execution model

## The pieces
📖 Learning Spark: [p. 10–14](/books/learning_spark#page=34)

| Piece | What it is | In this lab |
|---|---|---|
| **Driver** | The JVM that holds your `SparkSession`, builds plans and schedules tasks | runs in the `spark-master` container |
| **Cluster manager** | Hands out resources (standalone, YARN, Kubernetes) | standalone master |
| **Worker** | A machine (here, a container) that offers cores and memory | `spark-worker-1..3` |
| **Executor** | A JVM on a worker that runs tasks and holds cached data | one per worker |

With `local[2]` there are no separate executors: the driver JVM runs tasks on 2 threads.

## From code to tasks
📖 Learning Spark: [p. 25–28](/books/learning_spark#page=49)

- **Transformations** (`select`, `filter`, `groupBy`) only build a logical plan.
- An **action** (`collect`, `count`, `write`) submits one or more **jobs**.
- A job splits into **stages** wherever data must move between partitions (a shuffle).
- A stage has one **task** per partition. A task runs on one core.

Steps with no data movement (**narrow**: filter, select) are pipelined into one stage. **Wide** steps (groupBy, join, distinct, repartition) usually need a shuffle.

## Scheduling
The **DAG scheduler** turns the plan's dependency graph into stages. The **task scheduler** sends tasks to free cores, preferring ones close to the data. A failed task is retried (4 attempts by default). Lost partitions are rebuilt from **lineage**, the recorded steps that produced them. That is why Spark can tolerate failures without copying every intermediate result.

## The same ideas in the book
📖 In the book: [p. 20–24](/books/spark_definitive_guide#page=20)

A **Spark Application** is one driver process plus its executors. The driver does three jobs: keeps information about the application, responds to your program, and analyses, distributes and schedules work. Executors do two: run the code they are given and report back. There is **one SparkSession per application**, and Python code is translated into work for the executor JVMs.

## DataFrames and partitions
📖 In the book: [p. 24–25](/books/spark_definitive_guide#page=24)

A DataFrame is a table with a **schema**, spread over the cluster in **partitions** (chunks of rows that live on one machine). Parallelism is limited by both: one partition with a thousand executors runs one task; a thousand partitions with one core also runs one at a time.

## Transformations, lazy evaluation, actions
📖 Learning Spark: [p. 28–31](/books/learning_spark#page=52)

📖 In the book: [p. 25–28](/books/spark_definitive_guide#page=25)

DataFrames are **immutable**: a transformation returns a new one. **Narrow** transformations (each input partition feeds one output partition) are pipelined in memory. **Wide** ones shuffle, and shuffle output is written to disk. Because nothing runs until an action, Spark can optimise the whole chain, for example pushing a filter down into the data source so unwanted rows are never read (**predicate pushdown**).

There are three kinds of action: view in the console (`show`), bring back to your program (`collect`, `take`, `count`), and write out (`write`).

## The Spark UI
📖 Learning Spark: [p. 31–33](/books/learning_spark#page=55)

📖 In the book: [p. 28–29](/books/spark_definitive_guide#page=28)

While an application runs, the driver serves a web page on port 4040 showing jobs, stages and tasks. Chapter 18 covers it properly.

## The end-to-end example: read a plan from the bottom up
📖 In the book: [p. 29–38](/books/spark_definitive_guide#page=29)

```python
flights = (spark.read.option("inferSchema", "true").option("header", "true")
           .csv("/data/flight-data/csv/2015-summary.csv"))
spark.conf.set("spark.sql.shuffle.partitions", "5")
(flights.groupBy("DEST_COUNTRY_NAME").sum("count")
        .withColumnRenamed("sum(count)", "destination_total")
        .sort(desc("destination_total")).limit(5).explain())
```
Read a physical plan **from the bottom** (the source) **to the top** (the result):

- `FileScan csv`: read the file.
- `HashAggregate ... partial_sum`: each partition adds up its own rows first.
- `Exchange hashpartitioning(..., 5)`: the shuffle, into 5 partitions.
- `HashAggregate ... sum`: the final totals.
- `TakeOrderedAndProject`: Spark merged the sort and limit into a cheap top-N, not a full sort.

`groupBy` alone gives a **grouped** object, not a DataFrame: it needs an aggregation before you can use it.

## SQL and DataFrames are the same thing
📖 In the book: [p. 32–34](/books/spark_definitive_guide#page=32)

`df.createOrReplaceTempView("flights")` then `spark.sql(...)`. The SQL version and the DataFrame version compile to the **same physical plan**, so choose by readability, not speed.

**Since the book:** the default is still 200 shuffle partitions, but Adaptive Query Execution is now on and merges small ones at run time, so the number you see can be lower.

## Lab
`./run.ps1 01`. No job exists until `collect()`. You should see two stages: 4 tasks (the input partitions), then 6 (`spark.sql.shuffle.partitions` in this cluster's config). `Exchange` in the plan marks the boundary.

## Questions
1. Why does `filter` not create a new stage?
2. A stage has 200 tasks and you have 8 cores. What happens?
3. An executor dies halfway through a job. What has to be redone?
