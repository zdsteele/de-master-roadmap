# 11 — Tuning playbook, and what Databricks hides

## Playbook
📖 Learning Spark: [p. 173–177](/books/learning_spark#page=197)

1. Find the slowest **job**, then its slowest **stage** (Spark UI).
2. Compare median and max task: a large gap means **skew**.
3. Look at **shuffle read/write** and **spill**.
4. Look at **GC time** as a share of task time.
5. In the SQL tab, check rows and files read against what you expected.
6. Change **one** thing and measure again.

Usual order of fixes: read less, shuffle less, fix skew, fix partition counts, then add memory or machines.

| Symptom | Look at |
|---|---|
| One task much slower | skew (06) |
| All tasks slow, heavy spill | partition size (03, 07) |
| Scan reads far more than needed | filters and file layout (04, 09) |
| Many tiny tasks | partition count, small files (03, 09) |
| Driver fails | `collect`, large broadcast (02, 05) |

## Databricks
| Hidden or changed | What it is |
|---|---|
| Cluster manager | provisioned for you; on classic compute you still choose node types and autoscaling |
| **Photon** | a native C++ engine that runs supported operators outside the JVM; plans show `Photon` operators |
| **Serverless** | you do not size executors, few Spark settings can be changed, and the classic Spark UI is replaced by query profiles |
| Disk cache | keeps copies of remote files on local disks, separate from `persist()` |
| Extra defaults | optimized writes, auto compaction and clustering options, depending on the runtime and table |

Product behaviour changes often, so check the current Databricks documentation before relying on a row in that table. Partitions, shuffles, joins, skew and file layout still apply.

## Capstone
Take one slow query from lab 06 or `ex07`, and write up: the symptom, the evidence from the UI, the change, and the measured result.

## The book's chapter: two ways to speed things up
📖 In the book: [p. 317–319](/books/spark_definitive_guide#page=317)

**Indirect** changes help every job (design, data format, cluster settings, memory). **Direct** changes fix one slow stage. Measure first, or you cannot know you helped.

- **Language:** DataFrames, SQL and Datasets run at the same speed in every language. It only matters once you write UDFs or RDD code.
- **API:** get back to DataFrames and SQL as soon as possible; Catalyst writes better RDD code than you will.
- **RDD serialization:** Kryo, with registered classes.

## Sharing and scheduling
📖 In the book: [p. 319–320](/books/spark_definitive_guide#page=319)

Dynamic allocation, `spark.scheduler.mode=FAIR`, and `spark.cores.max` so one application cannot take everything.

## Data at rest
📖 In the book: [p. 320–323](/books/spark_definitive_guide#page=320)

- Favour **Parquet**: binary, columnar, with statistics. CSV is slow to parse and full of edge cases.
- Make files **splittable**. A ZIP or TAR cannot be split, and in current Spark neither can a single gzip file (the book is too optimistic about gzip): upload several files instead.
- **Partition** by what people filter on (date, customer), but not so finely that you get floods of small files.
- **Bucket** on join keys to avoid shuffles.
- Aim for files of **at least tens of MB**.
- **Data locality** matters only when storage runs on the same machines (HDFS).
- **Statistics** let the cost-based optimizer choose joins: `ANALYZE TABLE t COMPUTE STATISTICS FOR COLUMNS a, b`. Named tables only.

## Shuffle settings
📖 In the book: [p. 323](/books/spark_definitive_guide#page=323)

An external shuffle service helps. More important is the partition count: too few and tasks are huge and skewed, too many and overhead dominates. Aim for **tens of MB or more per partition**.

## Memory pressure and garbage collection
📖 In the book: [p. 323–325](/books/spark_definitive_guide#page=323)

Structured APIs barely create JVM objects, so they avoid most GC trouble. For RDD and UDF code: turn on GC logging in `spark.executor.extraJavaOptions`, then learn the heap: **young** generation (Eden and two survivor spaces) for short-lived objects, **old** for long-lived ones. Repeated **full** collections during one task mean too little memory: lower `spark.memory.fraction`. Many **minor** collections: enlarge the young generation (`-Xmn`). Try G1 (`-XX:+UseG1GC`), now the default on modern Java.

## Direct fixes
📖 In the book: [p. 325–327](/books/spark_definitive_guide#page=325)

- **Parallelism:** at least 2 to 3 tasks per core for heavy stages (`spark.default.parallelism` for RDDs, `spark.sql.shuffle.partitions` for DataFrames).
- **Filter early**, ideally in the source.
- **Coalesce** to reduce partitions; **repartition** to balance, especially before a join or a cache.
- **Custom partitioners** (RDD only) as a last resort. **Avoid UDFs.**

## Caching, joins, aggregations, broadcast
📖 Learning Spark: [p. 187–197](/books/learning_spark#page=211)

📖 In the book: [p. 327–330](/books/spark_definitive_guide#page=327)

Cache only what you reuse. Favour equi-joins, filter with inner joins early, avoid Cartesian and full outer joins, collect statistics. For RDD aggregations use `reduceByKey`.

The book's closing order of priority: **(1) read as little data as possible, (2) enough parallelism and no skew, (3) the structured APIs.** Then find the slowest stage in the UI and work on that.
