# 26 — Stream processing: the ideas

## What it is
📖 Learning Spark: [p. 207–210](/books/learning_spark#page=231)

📖 In the book: [p. 332–333](/books/spark_definitive_guide#page=332)

📖 Course slides: [Streaming (DStreams and Structured), p. 4–23](/books/slides_streaming#page=4)

Processing data that never ends: each event is folded into a result as it arrives. Batch computes once over a fixed input. Real systems mix both, so the same business logic should give the same answer either way.

## What it is used for
📖 In the book: [p. 333–335](/books/spark_definitive_guide#page=333)

Alerts, real-time reporting, **incremental ETL** ("my batch job, but streaming", the most common), keeping a serving store current, real-time decisions such as fraud checks, and online learning.

Why bother: **lower latency**, and often **less work**, because the engine remembers what it has computed and only processes new data.

## What makes it hard
📖 In the book: [p. 335–336](/books/spark_definitive_guide#page=335)

Data arrives **late and out of order**. You must keep **state** (and it can be huge), handle machine failure without losing or repeating records, cope with skew and bursts, decide when a result is final, write output transactionally, and change the code of a job that never stops.

## Design choices every system makes
📖 In the book: [p. 336–339](/books/spark_definitive_guide#page=336)

| Choice | Options |
|---|---|
| API | record-at-a-time (you manage state and recovery, as in Storm) or **declarative** (you say what; the engine handles the rest) |
| Time | **processing time** (when it arrives) or **event time** (when it happened) |
| Execution | **continuous** (lowest latency, more overhead per record) or **micro-batch** (higher throughput, roughly 100 ms to seconds of latency) |

## Spark's two streaming APIs
📖 Learning Spark: [p. 209–213](/books/learning_spark#page=233)

📖 In the book: [p. 339–341](/books/spark_definitive_guide#page=339)

**DStreams** (2012): RDD-based micro-batches, no event time, little optimization. Legacy now.
**Structured Streaming** (2016): DataFrames and SQL on a stream, with event time and Catalyst. Use this.

**Since the book:** continuous processing exists but is still experimental. The important additions are the `availableNow` trigger, `foreachBatch`, stream-to-stream joins, the RocksDB state store and `transformWithState`.

## Questions
1. Why can a streaming job be cheaper than recomputing a 24-hour report every hour?
2. A phone loses signal and sends yesterday's events today. Which time should you group by?
3. When would micro-batching be the wrong choice?

## Answers
1. It keeps state and processes only the new hour.
2. Event time: the time inside the record.
3. When you need response times well under about 100 ms per event.
