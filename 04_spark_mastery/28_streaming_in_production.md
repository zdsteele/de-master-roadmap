# 28 — Streaming in production

## Checkpoints
📖 Learning Spark: [p. 219–223](/books/learning_spark#page=243)

📖 In the book: [p. 386–387](/books/spark_definitive_guide#page=386)

```python
query = df.writeStream.option("checkpointLocation", "/reliable/path").outputMode("append").start(out)
```
The checkpoint holds the offsets of each batch and the state. Restart pointing at it and the query resumes. Lose it and you start again. One checkpoint per query, on reliable storage.

## Changing a running application
📖 In the book: [p. 387–388](/books/spark_definitive_guide#page=387)

- **Allowed** between restarts: fixing a UDF with the same signature, and many small changes such as a filter or an added column.
- **Not allowed:** changing the aggregation keys or the shape of the state. You need a new checkpoint (and a plan for backfill).
- **Upgrading Spark:** patch and usually minor versions can reuse the checkpoint; read the release notes.

## Sizing and rescaling
📖 Learning Spark: [p. 262–264](/books/learning_spark#page=286)

📖 In the book: [p. 388–389](/books/spark_definitive_guide#page=388)

Give it headroom for bursts. If input rate stays above processing rate, scale up. Some settings need a restart: a stream with state **keeps the number of shuffle partitions it started with**, recorded in the checkpoint.

## Metrics
📖 Learning Spark: [p. 223–226](/books/learning_spark#page=247)

📖 In the book: [p. 389–391](/books/spark_definitive_guide#page=389)

```python
query.status            # what it is doing now
query.lastProgress      # the last batch
query.recentProgress    # recent batches
```
Watch **input rate against processed rate** (falling behind?), **batch duration** (`durationMs`), and `stateOperators.numRowsTotal` (state growing without bound?).

## Watching and alerting
📖 In the book: [p. 391–393](/books/spark_definitive_guide#page=391)

In the UI a stream is a long series of small jobs (Spark 3.0 added a Structured Streaming tab; the book predates it). Alert on failure and on lag, not by staring at a dashboard. A **StreamingQueryListener** gets start, progress and termination events and can forward them to Prometheus, logs or Kafka (Python support arrived in 3.4).

## Questions
1. Batches take 90 s and the trigger is 60 s. What happens and what do you check?
2. You add a column to the `groupBy` and the restart fails. Why?
3. Which number tells you the watermark is not cleaning up?

## Answers
1. The stream falls behind. Compare input and processed rates, find the slow stage, then add resources or cut the work per batch.
2. The saved state is keyed by the old columns.
3. State rows that only ever rise.
