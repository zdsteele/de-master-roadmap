# 03 — Partitions and shuffles

## Partitions
A partition is the unit of parallelism: one task, one partition, one core. Too few means idle cores and huge tasks. Too many means scheduling overhead and tiny files.

- File reads: splits of up to `spark.sql.files.maxPartitionBytes` (128 MB).
- After a shuffle: `spark.sql.shuffle.partitions` (default 200; this lab's config uses 6), possibly merged by AQE.

## What a shuffle does
1. **Map side:** each task assigns rows to a target partition (usually a hash of the key), sorts them by target and writes shuffle files to **local disk**.
2. **Reduce side:** each task in the next stage fetches its slice from every map output, over the network in a real cluster.

So a shuffle costs serialization, disk I/O, network and often a sort. Reducing shuffled bytes is usually the biggest win: filter and select early, and use aggregations that combine on the map side (`partial_count` in plans).

## coalesce and repartition
- `coalesce(n)` merges existing partitions with no shuffle. It can only reduce, can leave sizes uneven, and can lower the parallelism of the steps before it.
- `repartition(n)` or `repartition(n, col)` does a full shuffle and can increase or decrease.

## Lab
`./run.ps1 03`. Look for `Coalesce` versus `Exchange RoundRobinPartitioning`. Compare the timings for 2, 8, 200 and 2000 partitions. The final table shows that hashing 1000 keys into 8 partitions is not perfectly even.

## Questions
1. Why is `coalesce(1)` before a write risky for a large job?
2. You shuffle 200 GB. Roughly how many partitions for 100–200 MB each?
3. Why must a failed reducer sometimes cause a map stage to rerun?
