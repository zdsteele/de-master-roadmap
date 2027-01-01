# 22 — How Spark runs on a cluster

## The three parts
📖 Learning Spark: [p. 10–14](/books/learning_spark#page=34)

📖 In the book: [p. 253–254](/books/spark_definitive_guide#page=253)

📖 Course slides: [Spark performance, p. 4–11](/books/slides_performance#page=4)

- **Driver**: the process in charge. Holds the application's state, talks to the cluster manager for resources, schedules tasks.
- **Executors**: processes that run tasks and report back. Each application has **its own**.
- **Cluster manager**: manages the machines (standalone, YARN; Kubernetes today). It has its own "master" and "worker" words, which mean daemons on machines, not Spark's processes.

## Execution modes
📖 In the book: [p. 254–256](/books/spark_definitive_guide#page=254)

| Mode | Driver runs | Use |
|---|---|---|
| **cluster** | on a machine inside the cluster | production jobs |
| **client** | on the machine that submitted | shells, notebooks, edge nodes |
| **local** | everything in one process, on threads | learning and tests |

In client mode, if your laptop sleeps, the application dies.

## Life cycle from outside
📖 In the book: [p. 256–260](/books/spark_definitive_guide#page=256)

1. **Request:** `spark-submit` asks the cluster manager for a driver.
2. **Launch:** your code starts and creates a SparkSession, which asks for executors. The manager starts them and tells the driver where they are.
3. **Execution:** the driver sends tasks; executors run them and report.
4. **Completion:** the driver exits, and the manager shuts the executors down.

## SparkSession and SparkContext
📖 In the book: [p. 260–262](/books/spark_definitive_guide#page=260)

```python
spark = SparkSession.builder.master("local").appName("Word Count").config("spark.some.option", "v").getOrCreate()
```
Older code creates `SparkContext`, `SQLContext` or `HiveContext` directly. The session wraps them; use `getOrCreate`.

## A job, taken apart
📖 In the book: [p. 262–265](/books/spark_definitive_guide#page=262)

```python
df1 = spark.range(2, 10000000, 2); df2 = spark.range(2, 10000000, 4)
step1 = df1.repartition(5); step12 = df2.repartition(6)
step2 = step1.selectExpr("id * 5 as id")
step3 = step2.join(step12, ["id"])
step3.selectExpr("sum(id)").collect()          # 2500000000000
```
One action, so one job, in **six stages**:

| Stage | Tasks | Why that many |
|---|---|---|
| 1, 2 | 8 each | `range` makes 8 partitions here (it follows the core count) |
| 3, 4 | 6 and 5 | the two `repartition` shuffles |
| 5 | 200 | the join shuffle: `spark.sql.shuffle.partitions` |
| 6 | 1 | the final total in one partition |

**Since the book:** with Adaptive Query Execution on (the default), Spark coalesces the 200, may pick a different join, and can split one action into several jobs, so your numbers will differ. Set `spark.sql.adaptive.enabled=false` to reproduce the book.

## Stages, tasks and the number of partitions
📖 In the book: [p. 263–265](/books/spark_definitive_guide#page=263)

A **stage** is work that can be done without moving data; a new one starts after every shuffle. A **task** is one stage's work on one partition, on one core. More partitions means more possible parallelism.

Rule of thumb in the book: more partitions than executors, by a few times. For a laptop, set shuffle partitions far below 200.

## Pipelining and shuffle files
📖 In the book: [p. 265–266](/books/spark_definitive_guide#page=265)

**Pipelining:** steps that need no data movement run together on each record (`map`, `filter`, `map`), with nothing written in between. This is a large part of why Spark beats MapReduce.

**Shuffle persistence:** the sending tasks write shuffle files to **local disk**, and the receiving stage fetches them. So a failed reduce task is rerun without redoing the maps, and a later job over the same data can **skip** those stages (shown as "skipped" in the UI).

## Questions
1. Where does the driver run in cluster mode, and in client mode?
2. Why is there a stage boundary at a shuffle?
3. The UI shows a stage as "skipped". Is something wrong?
4. An executor dies after finishing its map tasks. What may Spark have to redo, and why?

## Answers
1. Cluster: on a worker inside the cluster. Client: on the submitting machine.
2. The next step needs all rows of a key together, so every sending task must write its output before the receivers can finish.
3. No. Its shuffle output already existed and was reused.
4. Its map tasks: their shuffle files were on that machine's local disk (unless an external shuffle service holds them).
