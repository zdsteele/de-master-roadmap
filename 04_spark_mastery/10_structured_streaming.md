# 10 — Structured Streaming

A stream is treated as a table that keeps growing. By default Spark processes it as a series of **micro-batches** using the same engine as batch.

| Concept | Meaning |
|---|---|
| **Trigger** | how often a batch starts |
| **Checkpoint** | saved offsets, commits and state, used to resume |
| **State** | what must be remembered between batches (windows, joins, dedup) |
| **Watermark** | how late data may arrive; lets Spark finalize windows and drop old state |
| **Output mode** | append (final rows), update (changed rows), complete (whole result) |

End-to-end **exactly-once** needs a replayable source, the checkpoint, and an idempotent or transactional sink (Delta is one).

## The model
📖 Learning Spark: [p. 210–213](/books/learning_spark#page=234)

📖 In the book: [p. 342–343](/books/spark_definitive_guide#page=342)

A stream is a table that keeps being appended to. You write the same DataFrame query as for batch; Spark "incrementalizes" it, keeping what it needs in a state store and using checkpoints and a write-ahead log for recovery.

## Sources, sinks, output modes, triggers
📖 In the book: [p. 344–345](/books/spark_definitive_guide#page=344)

| Piece | Choices |
|---|---|
| Source | Kafka, files in a directory, socket (testing) |
| Sink | Kafka, files, `foreach`, console and memory (testing) |
| Output mode | **append**, **update**, **complete** |
| Trigger | as fast as possible (default), every N seconds, once |

The only "action" is starting the query.

## A first stream
📖 Learning Spark: [p. 213–223](/books/learning_spark#page=237)

📖 In the book: [p. 346–350](/books/spark_definitive_guide#page=346)

```python
static = spark.read.json("/data/activity-data/")
streaming = spark.readStream.schema(static.schema).option("maxFilesPerTrigger", 1).json("/data/activity-data")
counts = streaming.groupBy("gt").count()
query = counts.writeStream.queryName("activity_counts").format("memory").outputMode("complete").start()
spark.sql("SELECT * FROM activity_counts").show()
query.awaitTermination()        # without this a script exits and the stream dies
```
Streams do not infer schemas unless you switch it on; give one. `spark.streams.active` lists running queries. Lower the shuffle partitions for small local data.

## What transformations work
📖 In the book: [p. 350–352](/books/spark_definitive_guide#page=350)

Almost everything: select, filter, functions, aggregations (including cube), joins with static data. Not allowed: sorting without an aggregation, and (at the time of the book) chaining aggregations.

## Files and Kafka
📖 Learning Spark: [p. 226–230](/books/learning_spark#page=250)

📖 In the book: [p. 353–356](/books/spark_definitive_guide#page=353)

A file must appear in the input directory **atomically** (write elsewhere, then move), or a half-written file gets read.

```python
raw = (spark.readStream.format("kafka")
       .option("kafka.bootstrap.servers", "host:9092")
       .option("subscribe", "topic1")          # or assign, or subscribePattern
       .option("startingOffsets", "earliest")  # only for a brand-new query
       .load())                                # key, value (binary), topic, partition, offset, timestamp
(df.selectExpr("CAST(key AS STRING)", "CAST(value AS STRING)")
   .writeStream.format("kafka").option("kafka.bootstrap.servers", "host:9092")
   .option("topic", "out").option("checkpointLocation", "/chk/out").start())
```
`maxOffsetsPerTrigger` limits batch size; `failOnDataLoss` (default true) fails when offsets have disappeared.

## Your own sink, and the test sources
📖 In the book: [p. 356–358](/books/spark_definitive_guide#page=356)

`foreach` takes a writer with `open(partitionId, version)`, `process(row)`, `close(error)`; open connections in `open`, and use the partition and version to skip work already done after a retry. Socket, console and memory are for testing only: none is fault tolerant.

## Output modes, precisely
📖 In the book: [p. 358–360](/books/spark_definitive_guide#page=358)

- **Append:** each row written once. With a watermark, a window appears only when it is final.
- **Update:** only rows that changed; the sink must support it.
- **Complete:** the whole result every time; only for aggregations, and state is never dropped.

Aggregation without event time: complete or update. With a watermark: all three. A plain map or filter: append or update.

## Triggers, and Datasets
📖 In the book: [p. 360–362](/books/spark_definitive_guide#page=360)

`trigger(processingTime="5 seconds")` waits for the next tick (and fewer, larger files). `trigger(once=True)` processes what is new and stops: a batch job with streaming bookkeeping. Typed Datasets work on streams in Scala.

**Since the book:** use `trigger(availableNow=True)` rather than `once`; it respects the rate limits. Python has **`foreachBatch`**, which hands each micro-batch to you as a normal DataFrame (the usual way to MERGE into Delta), and `foreach` as well. Stream-to-stream joins are supported.

## Lab
`./run.ps1 10`. In append mode only windows older than the watermark are emitted, so the newest window is missing from the output. The first window is partial.

Then do Delta Lake lesson 4, which shows checkpoint and late-data failures.

## Questions
1. What grows without bound if a stateful query has no watermark?
2. What happens if you delete the checkpoint and restart?
3. Why is the latest window not in the output yet?
