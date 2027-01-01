# 20 — Key-value RDDs, shuffles by hand, partitioners and serialization

## Key-value RDDs
📖 In the book: [p. 230–233](/books/spark_definitive_guide#page=230)

Any RDD of pairs gets the `...ByKey` methods.

```python
words.map(lambda w: (w.lower(), 1))
keyed = words.keyBy(lambda w: w.lower()[0])
keyed.mapValues(str.upper)           # keys unchanged, so the partitioning is kept
keyed.keys(); keyed.values(); keyed.lookup("s")
```
Prefer `mapValues` to `map` on pairs: Spark knows the keys did not change and will not shuffle again. `sampleByKey` samples a different fraction for each key.

## The most important comparison: groupByKey vs reduceByKey
📖 In the book: [p. 233–235](/books/spark_definitive_guide#page=233)

📖 Course slides: [Spark performance, p. 12–15](/books/slides_performance#page=12)

```python
chars.groupByKey().mapValues(sum)          # every value crosses the network, then is held in memory
chars.reduceByKey(lambda a, b: a + b)      # combined inside each partition first, then shuffled
```
`groupByKey` moves all values and must hold each key's values on one executor, so a skewed key can cause OutOfMemoryError. `reduceByKey` sends one partial result per key per partition.

The book says `reduceByKey` incurs no shuffle. It **does** shuffle; it just shuffles far less. The function must be associative, and order is not guaranteed.

This is the same "partial then final" idea you see as `partial_sum` in a DataFrame plan.

## The other aggregations
📖 In the book: [p. 235–237](/books/spark_definitive_guide#page=235)

📖 Course slides: [RDDs, p. 37–43](/books/slides_rdd#page=37)

| Method | Use |
|---|---|
| `aggregate(zero, inPartition, across)` | different result type; final merge on the driver |
| `treeAggregate` | same, merged in layers so the driver is not swamped |
| `aggregateByKey(zero, inPartition, across)` | the same per key |
| `combineByKey(create, addValue, merge)` | the general form the others are built on |
| `foldByKey(zero, f)` | reduce with a neutral starting value |

`aggregateByKey` earns its place when the result has a different type from the values. An average needs a running `(sum, count)`:

```python
marks.aggregateByKey((0, 0),
    lambda acc, m: (acc[0] + m, acc[1] + 1),      # add one value, inside a partition
    lambda x, y: (x[0] + y[0], x[1] + y[1]))      # merge two partial results, across partitions
     .mapValues(lambda s: s[0] / s[1])
```

## CoGroups, joins, zip
📖 In the book: [p. 237–239](/books/spark_definitive_guide#page=237)

`a.cogroup(b)` gives, per key, the values from both sides; joins are built on it: `join`, `fullOuterJoin`, `leftOuterJoin`, `rightOuterJoin`, `cartesian` (dangerous). Each takes an optional number of output partitions. `zip` pairs two RDDs by position and needs the same number of partitions and elements.

If both sides end up grouped by key anyway, use `cogroup` directly. Flattening, joining and then grouping again packs and unpacks the same groups for nothing.

## Controlling partitions, custom partitioners
📖 In the book: [p. 239–242](/books/spark_definitive_guide#page=239)

`coalesce` (merge without shuffle), `repartition` (shuffle), `repartitionAndSortWithinPartitions` (sort as part of the shuffle, cheaper than sorting afterwards).

A **custom partitioner** decides which partition each key goes to. It exists only for RDDs and is the main reason to drop down: to spread out skewed keys, or to keep related data together across iterations (PageRank).

```python
def part(customer_id):
    return 0 if customer_id in (17850, 12583) else random.randint(1, 2)   # huge customers get their own partition
keyed.partitionBy(3, part)
```
(A random partitioner spreads load, but the same key no longer always goes to the same place. That breaks anything that relies on keys being together.) Built in: `HashPartitioner` (discrete keys) and `RangePartitioner` (ordered keys); DataFrames use both.

## Serialization
📖 In the book: [p. 242–243](/books/spark_definitive_guide#page=242)

Anything sent to executors or shuffled must be serialized. The default Java serialization is slow; **Kryo** is often about 10× faster and smaller: `spark.serializer=org.apache.spark.serializer.KryoSerializer`, with `registerKryoClasses` for your own classes. DataFrames use their own binary format (Tungsten), so this matters mainly for RDDs and cached JVM objects. It does not change how Python objects are pickled.

## Lab
`./run.ps1 20`. Look at the shuffle bytes: `groupByKey` writes about a thousand times more than `reduceByKey` for the same total. `map` loses the partitioner and costs a second shuffle; `mapValues` does not. The hash partitioner puts the hot key's 9,000 rows in one partition with other keys; the custom one gives it a partition of its own (it cannot split a single key).

## Questions
1. Why does `reduceByKey` shuffle less than `groupByKey`?
2. Why does `mapValues` help after a `partitionBy`?
3. When would you write a custom partitioner?
4. Practice: you have `(make, origin, weight)` rows for cars. How would you get the average weight of each American make, heaviest first, with RDD methods?

## Answers
1. It combines values within each partition before the shuffle, so at most one record per key per partition moves.
2. Spark knows the keys are unchanged, keeps the partitioner, and avoids another shuffle.
3. When hashing gives badly uneven partitions, or when you need specific keys placed together across several operations.
4. `filter` to American, `map` to `(make, weight)`, `aggregateByKey` with a `(sum, count)` pair, `mapValues` to divide, then `sortBy` the average with `ascending=False`.
