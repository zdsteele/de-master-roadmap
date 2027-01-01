# 25 — Monitoring, the Spark UI and debugging

## What you can watch
📖 In the book: [p. 296–298](/books/spark_definitive_guide#page=296)

Four levels: the **application** (Spark UI, logs), the **JVM** (`jstack`, `jmap`, `jstat`, `jconsole`), the **machine** (CPU, network, disk: `iostat`, `dstat`) and the **cluster** (the manager, Prometheus and the like). The **driver** matters most: all the application's state is there. Spark exports metrics through `conf/metrics.properties`.

## Logs
📖 In the book: [p. 298–299](/books/spark_definitive_guide#page=298)

```python
spark.sparkContext.setLogLevel("INFO")
```
Executor logs are on the workers (reachable from the UI). Python cannot write through Spark's Java logger, but `logging` and `print` go to stderr. Keep logs off the machine that might disappear.

## The Spark UI
📖 Learning Spark: [p. 197–205](/books/learning_spark#page=221)

📖 In the book: [p. 299–305](/books/spark_definitive_guide#page=299)

Port 4040 on the driver (4041, 4042 for more applications). Tabs: **Jobs, Stages, Storage, Environment, SQL, Executors** (and Structured Streaming).

Walk through the book's query:

```python
(spark.read.option("header", "true").csv("/data/retail-data/all/online-retail-dataset.csv")
      .repartition(2).selectExpr("instr(Description, 'GLASS') >= 1 as is_glass")
      .groupBy("is_glass").count().collect())
```
Three stages of **8, 2 and 200 tasks**: 8 because a splittable CSV was divided among the cores, 2 because of `repartition(2)`, 200 from the shuffle partitions default. The six rows leaving the middle stage are 3 groups × 2 partitions: the partial aggregation.

How to investigate, in order:

1. **SQL tab:** which operator has the big row counts or the time.
2. **Stage page, Summary Metrics:** compare the **median with the max** task time and shuffle read. A big gap is skew.
3. Spill, GC time and failed tasks in the same view.
4. **Executors tab:** is one machine doing far more, or struggling?

## REST API and history server
📖 In the book: [p. 305–306](/books/spark_definitive_guide#page=305)

`http://localhost:4040/api/v1` gives the UI's numbers as JSON. The UI dies with the application; set `spark.eventLog.enabled=true` and `spark.eventLog.dir` and the **History Server** rebuilds it later. Your app's cluster does this (port 18080).

## First aid
| Symptom | Likely causes and what to try | Book |
|---|---|---|
| Jobs never start | executors cannot reach the driver, or you asked for more memory or cores than exist | p. 307 |
| Fails before running | analysis error: wrong column, table or path | p. 308 |
| Fails part-way | data changed or breaks the schema; your own code raising | p. 308–309 |
| A few tasks much slower | skew (hot keys, many NULLs), or a bad machine: check task sizes, repartition, filter NULL keys | p. 309–310 |
| Slow aggregation | skew; `collect_list`/`collect_set`; placeholders like `"EMPTY"` instead of NULL | p. 310–311 |
| Slow join | filter first, order joins so filtering ones run first, pre-partition, broadcast, `ANALYZE TABLE` | p. 311–312 |
| Slow reads or writes | network, locality; speculation (risky with non-atomic writes) | p. 312–313 |
| Driver out of memory | `collect`, a huge broadcast, a long-running app | p. 313–314 |
| Executor out of memory | more partitions, more memory, fewer UDFs; Python worker memory is outside the heap | p. 314 |
| Unexpected NULLs | changed format, silent casts: check `printSchema` and `cast` in the plan | p. 314–315 |
| No space left on disk | shuffle files and logs; skew fills one node | p. 315 |
| Serialization errors | your function captures something unserializable, often a whole object: copy the field to a local variable | p. 315–316 |

📖 In the book: [p. 307–308](/books/spark_definitive_guide#page=307), [p. 309–310](/books/spark_definitive_guide#page=309), [p. 311–312](/books/spark_definitive_guide#page=311), [p. 313–314](/books/spark_definitive_guide#page=313), [p. 315–316](/books/spark_definitive_guide#page=315)

**Since the book:** ANSI mode makes many silent NULLs into errors. The book says `collect_list` returns everything to the driver; it does not, the lists are built on executors (they are still expensive and memory-hungry).

## Questions
1. In a stage the median task takes 5 s and the longest 4 minutes. What is it and how do you confirm it?
2. Why did the book's small query use 200 tasks in its last stage?
3. The application has ended. How do you see its UI?

## Answers
1. Skew. Compare shuffle read size and records for the max and median tasks, then look for the key with far more rows.
2. `spark.sql.shuffle.partitions` defaults to 200 (with AQE on, today it would be merged down).
3. The history server, if event logging was on.
