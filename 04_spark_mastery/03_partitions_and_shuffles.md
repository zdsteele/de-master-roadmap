# 03 — Partitions and shuffles

## Partitions
📖 Learning Spark: [p. 180–183](/books/learning_spark#page=204)

A partition is the unit of parallelism: one task, one partition, one core. Too few means idle cores and huge tasks. Too many means scheduling overhead and tiny files.

- File reads: splits of up to `spark.sql.files.maxPartitionBytes` (128 MB).
- After a shuffle: `spark.sql.shuffle.partitions` (default 200; this lab's config uses 6), possibly merged by AQE.

## What a shuffle does
📖 Learning Spark: [p. 30–31](/books/learning_spark#page=54)

1. **Map side:** each task assigns rows to a target partition (usually a hash of the key), sorts them by target and writes shuffle files to **local disk**.
2. **Reduce side:** each task in the next stage fetches its slice from every map output, over the network in a real cluster.

So a shuffle costs serialization, disk I/O, network and often a sort. Reducing shuffled bytes is usually the biggest win: filter and select early, and use aggregations that combine on the map side (`partial_count` in plans).

## coalesce and repartition
- `coalesce(n)` merges existing partitions with no shuffle. It can only reduce, can leave sizes uneven, and can lower the parallelism of the steps before it.
- `repartition(n)` or `repartition(n, col)` does a full shuffle and can increase or decrease.

## From your code to files in a table

The cluster:

- **Driver**: plans the work and hands out tasks.
- **Node**: one machine.
- **Executor**: a program on a node that runs tasks. It has a few **cores**, and one core runs one task at a time.

So 3 executors with 4 cores each can run 12 tasks at once.

What happens when you run this:

```
(spark.read.format("delta").load(source)     # say this gives 200 partitions
    .filter("amount > 0")
    .repartition(10)
    .write.format("delta").mode("append").save(target))
```

1. **Nothing runs** until the last line. Spark only builds a plan.
2. The write starts a **job**.
3. The job is cut into **stages** at each shuffle. `repartition` is a shuffle.
4. **Stage 1** has 200 tasks: read and filter one partition each. With 12 cores, 12 run at once. A core takes the next task when it finishes one.
5. **Shuffle**: each task splits its rows into 10 groups, and the groups travel to the next stage.
6. **Stage 2** has 10 tasks. Each one writes its own Parquet file. All 10 can run at once.
7. When **all** tasks have succeeded, Delta adds **one** entry to the log that lists the 10 new files. Readers see all of them or none.

An append never rewrites the files that are already there.

## Two meanings of "partition"

| | Spark partition | Table partition |
|---|---|---|
| What it is | A slice of rows one task works on | A folder of files |
| Where it lives | In memory, while the job runs | On disk, in the table |
| Made by | `repartition`, `coalesce` | `partitionBy("state")` |
| Remembered next time? | No | Yes |

Each task writes its own files. In a partitioned table it writes one file into **each folder it has rows for**. Three tasks that each hold rows from two states:

| Before the write | Files written | Why |
|---|---|---|
| nothing | 6 | 3 tasks x 2 states |
| `repartition("state")` | 2 | each state is in only one task |
| `coalesce(1)` | 2 | one task, one file per state |

The table lands every row in the right folder whatever you do in Spark. Repartitioning only changes **how many files** end up there, and how big they are.

## What the book says about partition counts
📖 In the book: [p. 86–87](/books/spark_definitive_guide#page=86), [p. 264–265](/books/spark_definitive_guide#page=264), [p. 323](/books/spark_definitive_guide#page=323)

A shuffle produces `spark.sql.shuffle.partitions` partitions (default 200). Use more partitions than cores, by a few times; on a laptop set it far below 200; aim for at least tens of MB of data per shuffle partition. `repartition` shuffles (up or down, or by a column); `coalesce` only merges, without a shuffle.

## Lab
`./run.ps1 03`. Look for `Coalesce` versus `Exchange RoundRobinPartitioning`. Compare the timings for 2, 8, 200 and 2000 partitions. The hashing table shows that 1000 keys do not spread perfectly evenly over 8 partitions. The last part writes a small Delta table four ways and prints the files each write made.

## Questions
1. Why is `coalesce(1)` before a write risky for a large job?
2. You shuffle 200 GB. Roughly how many partitions for 100–200 MB each?
3. Why must a failed reducer sometimes cause a map stage to rerun?
4. 8 tasks each hold rows from 5 states. How many files does `partitionBy("state")` write? How would you get 5?
