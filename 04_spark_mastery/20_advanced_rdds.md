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

```python
chars.groupByKey().mapValues(sum)          # every value crosses the network, then is held in memory
chars.reduceByKey(lambda a, b: a + b)      # combined inside each partition first, then shuffled
```
`groupByKey` moves all values and must hold each key's values on one executor, so a skewed key can cause OutOfMemoryError. `reduceByKey` sends one partial result per key per partition.

The book says `reduceByKey` incurs no shuffle. It **does** shuffle; it just shuffles far less. The function must be associative, and order is not guaranteed.

This is the same "partial then final" idea you see as `partial_sum` in a DataFrame plan.

## The other aggregations
📖 In the book: [p. 235–237](/books/spark_definitive_guide#page=235)

| Method | Use |
|---|---|
| `aggregate(zero, inPartition, across)` | different result type; final merge on the driver |
| `treeAggregate` | same, merged in layers so the driver is not swamped |
| `aggregateByKey(zero, inPartition, across)` | the same per key |
| `combineByKey(create, addValue, merge)` | the general form the others are built on |
| `foldByKey(zero, f)` | reduce with a neutral starting value |

## CoGroups, joins, zip
📖 In the book: [p. 237–239](/books/spark_definitive_guide#page=237)

`a.cogroup(b)` gives, per key, the values from both sides; joins are built on it: `join`, `fullOuterJoin`, `leftOuterJoin`, `rightOuterJoin`, `cartesian` (dangerous). Each takes an optional number of output partitions. `zip` pairs two RDDs by position and needs the same number of partitions and elements.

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

## Questions
1. Why does `reduceByKey` shuffle less than `groupByKey`?
2. Why does `mapValues` help after a `partitionBy`?
3. When would you write a custom partitioner?

## Answers
1. It combines values within each partition before the shuffle, so at most one record per key per partition moves.
2. Spark knows the keys are unchanged, keeps the partitioner, and avoids another shuffle.
3. When hashing gives badly uneven partitions, or when you need specific keys placed together across several operations.
