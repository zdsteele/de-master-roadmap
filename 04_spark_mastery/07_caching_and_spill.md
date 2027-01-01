# 07 — Caching and spill

## Caching
📖 Learning Spark: [p. 183–187](/books/learning_spark#page=207)

Without caching, each action recomputes the lineage (shuffle files already written may be reused). `persist()` keeps the result; it is lazy and fills on the first action.

- Cache when a costly result is reused several times.
- Do not cache what is used once or is cheap to reread.
- `unpersist()` when finished.
- The DataFrame default level is memory, then disk.

A **checkpoint** writes data out and cuts the lineage, which helps long iterative jobs.

## Spill
When a sort, join or aggregation cannot fit in its execution memory, it writes temporary data to local disk and merges it later. The job succeeds but slows down. The Stages tab shows *Spill (Memory)* and *Spill (Disk)*.

Fixes: more shuffle partitions, fewer columns, filter earlier, handle skew, then more memory per core.

## Caching, from the tuning chapter
📖 In the book: [p. 327–329](/books/spark_definitive_guide#page=327)

Caching costs serialization and space; data used once should not be cached. `cache()` is **lazy**: it fills as data is first computed, so call an action such as `count()` to fill it on purpose.

A difference worth knowing: an RDD cache is tied to **that object**. A DataFrame cache is keyed by the **query plan**, so another DataFrame with the same plan silently reuses it (and may see older data than you expect).

| Storage level | Meaning |
|---|---|
| `MEMORY_ONLY` | in memory; partitions that do not fit are recomputed (RDD default) |
| `MEMORY_AND_DISK` | overflow goes to disk (DataFrame default) |
| `..._SER` | stored serialized: smaller, more CPU (Java/Scala) |
| `DISK_ONLY` | disk |
| `..._2` | two copies |
| `OFF_HEAP` | outside the JVM heap, if enabled |

`unpersist()` when you are done.

## Lab
`./run.ps1 07 -Hold 300`. The second run without cache may already be faster (warm-up and file-system caching), so compare with care. `InMemoryTableScan` in the plan proves the cache is used. Check the Stages tab for spill; data this size may not trigger it. If not, raise the row count, or do Delta Lake lesson 7, which forces a spill.

## Questions
1. Why can caching make a job slower?
2. Why does more memory per **core** matter more than total executor memory?
3. When is writing a table better than `persist()`?
