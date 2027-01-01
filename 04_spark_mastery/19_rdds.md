# 19 — RDDs: the layer underneath

## Low-level APIs and when to use them
📖 In the book: [p. 214–215](/books/spark_definitive_guide#page=214)

Two things live down here: **RDDs** (distributed data) and **shared variables** (broadcast and accumulators). Use them for control the structured APIs do not give (such as exact data placement), for old code, or for shared variables. Know them anyway: **everything you write compiles to RDDs**, and the Spark UI talks in RDD terms.

`spark.sparkContext` is the way in.

## What an RDD is
📖 In the book: [p. 215–217](/books/spark_definitive_guide#page=215)

📖 Course slides: [RDDs, p. 8–19](/books/slides_rdd#page=8)

An immutable, partitioned collection of **arbitrary objects** with no schema. Five properties define one:

1. a list of partitions
2. a function to compute each partition
3. dependencies on parent RDDs
4. optionally, a **partitioner** (for key-value RDDs)
5. optionally, preferred locations (for example, where an HDFS block is)

That list is the whole model: lineage, scheduling and recovery all follow from it.

Spark cannot see inside your objects, so there is no column pruning, pushdown or compact format. In **Python** it is worse: every record goes to a Python process and back, like a row-by-row UDF.

## Creating RDDs
📖 In the book: [p. 217–219](/books/spark_definitive_guide#page=217)

```python
spark.range(10).rdd                                    # from a DataFrame (Row objects in Python)
rdd.toDF()                                             # and back
words = spark.sparkContext.parallelize("Spark The Definitive Guide : Big Data Processing Made Simple".split(" "), 2)
words.setName("myWords")                               # shows in the Spark UI
spark.sparkContext.textFile(path)                      # one record per line
spark.sparkContext.wholeTextFiles(path)                # (file name, whole contents)
```

## Transformations
📖 In the book: [p. 219–222](/books/spark_definitive_guide#page=219)

📖 Course slides: [RDDs, p. 22–36](/books/slides_rdd#page=22)

```python
words.distinct().count()                               # 10
words.filter(lambda w: w.startswith("S"))
words.map(lambda w: (w, w[0], w.startswith("S")))
words.flatMap(lambda w: list(w))                       # one input, many outputs
words.sortBy(lambda w: -len(w))
words.randomSplit([0.5, 0.5])
```

### Combining two RDDs
If `a` has M partitions and `b` has N:

| Operation | Partitions out | Shuffle? |
|---|---|---|
| `a.union(b)` | M + N | no (keeps duplicates) |
| `a.intersection(b)` | M + N | yes |
| `a.subtract(b)` | M + N | yes |
| `a.cartesian(b)` | M × N | no, but it produces every pair |

## Actions
📖 In the book: [p. 222–225](/books/spark_definitive_guide#page=222)

📖 Course slides: [RDDs, p. 44–56](/books/slides_rdd#page=44)

`reduce(f)` combines all values; `f` must be associative and commutative, because partitions finish in any order (the book's longest-word example can return either of two ties). Also `count`, `countApprox(timeout, confidence)`, `countApproxDistinct` (HyperLogLog), `countByValue` (loads the result into the driver), `first`, `max`, `min`, `take`, `takeOrdered`, `top`, `takeSample`.

## Saving, caching, checkpointing
📖 In the book: [p. 225–227](/books/spark_definitive_guide#page=225)

`saveAsTextFile` (one file per partition), sequence and Hadoop formats. `cache`/`persist` take a storage level (memory, disk, off-heap).

**Checkpointing** writes an RDD to reliable disk and **cuts its lineage**: later work starts from the files instead of replaying every step. It helps iterative jobs whose plans grow long. Set `sc.setCheckpointDir(...)` first. DataFrames have `checkpoint()` too.

## Working per partition
📖 In the book: [p. 227–229](/books/spark_definitive_guide#page=227)

Spark really executes **per partition**; `map` is a convenience over `mapPartitions`.

```python
words.pipe("wc -l").collect()                          # run an external program once per partition
words.mapPartitions(lambda it: [1]).sum()              # number of partitions
words.mapPartitionsWithIndex(lambda i, it: [f"partition {i}: {x}" for x in it]).collect()
df.foreachPartition(write_to_database)                 # one connection per partition, not per row
words.glom().collect()                                 # each partition as a list (small data only)
```
`foreachPartition` is the pattern worth remembering: open the connection once inside the partition. It works on DataFrames too.

**Since the book:** **Spark Connect** (and so Databricks serverless and shared clusters) does not offer RDDs or `sparkContext`. `mapInPandas` and `foreachPartition` on DataFrames cover most uses.

## Lab
`./run.ps1 19`. In the lineage, each step of indentation is a shuffle boundary. Compare the partition counts of the set operations with the table above. The setup counter runs 12 times with `map` and 3 with `mapPartitions`. In the timings, going DataFrame → `.rdd` is the slowest of all, because every row is turned into a Python `Row` first.

## Questions
1. Why is a Python RDD job usually far slower than the same DataFrame job?
2. What does checkpointing give you that caching does not?
3. Why open a database connection in `foreachPartition` rather than inside `map`?

## Answers
1. Every record is serialized to Python and back, and Spark cannot optimise through your functions or use its compact format.
2. It truncates the lineage and keeps the data on reliable storage. A cache keeps the lineage and can be evicted and recomputed.
3. `map` would open one per record. Per partition you open one and reuse it for all its rows.
