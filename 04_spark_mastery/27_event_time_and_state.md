# 27 — Event time, windows, watermarks and state

## Two clocks
📖 In the book: [p. 363–365](/books/spark_definitive_guide#page=363)

**Event time** is inside the data: when it happened. **Processing time** is when Spark sees it. Networks delay, repeat and reorder, so arrival order says little about what happened first.

## State
📖 Learning Spark: [p. 234–238](/books/learning_spark#page=258)

📖 In the book: [p. 365–366](/books/spark_definitive_guide#page=365)

Anything remembered between micro-batches: counts per window, keys already seen, open sessions. Spark keeps it in a **state store** (memory on the executors, saved to the checkpoint). For most queries it is managed for you.

## Windows
📖 Learning Spark: [p. 238–246](/books/learning_spark#page=262)

📖 In the book: [p. 366–371](/books/spark_definitive_guide#page=366)

📖 Course slides: [Streaming, p. 37–39](/books/slides_streaming#page=37)

```python
events = streaming.selectExpr("*", "cast(cast(Creation_Time as double)/1000000000 as timestamp) as event_time")
events.groupBy(window(col("event_time"), "10 minutes")).count()                  # tumbling: each event in one window
events.groupBy(window(col("event_time"), "10 minutes", "5 minutes")).count()     # sliding: each event in two
events.groupBy(window(col("event_time"), "10 minutes"), "User").count()
```
`window` is a struct with `start` and `end`.

## Watermarks: how late is too late
📖 In the book: [p. 371–374](/books/spark_definitive_guide#page=371)

```python
events.withWatermark("event_time", "30 minutes").groupBy(window(col("event_time"), "10 minutes", "5 minutes")).count()
```
The watermark is **the latest event time seen minus your threshold**. A window that ends before it is final: Spark can emit it (append mode) and **delete its state**. Without one, Spark keeps every window for ever.

Choosing it is a trade: longer catches more stragglers but holds more state and delays final results. In **complete** mode nothing is dropped.

## Removing duplicates
📖 In the book: [p. 374–375](/books/spark_definitive_guide#page=374)

```python
events.withWatermark("event_time", "5 seconds").dropDuplicates(["User", "event_time"])
```
This turns at-least-once delivery into one copy of each. Include the event time column so the watermark can clear old keys. **Since the book:** `dropDuplicatesWithinWatermark` (3.5+) handles duplicates whose timestamps differ.

## Arbitrary stateful processing
📖 Learning Spark: [p. 253–262](/books/learning_spark#page=277)

📖 In the book: [p. 375–377](/books/spark_definitive_guide#page=375)

For logic windows cannot express: windows by count, alerts after N events, sessions.

- `mapGroupsWithState`: one output row per group (update mode).
- `flatMapGroupsWithState`: zero or more rows (append or update).

**Time-outs** end idle state. By **processing time** (`setTimeoutDuration`): never earlier than D, but only when a batch runs. By **event time** (`setTimeoutTimestamp`, needs a watermark): fires once the watermark passes it, so it stalls if no new data arrives.

## The three examples
📖 In the book: [p. 377–385](/books/spark_definitive_guide#page=377)

In Scala: first and last time each user did each activity; an average every 500 readings per device (count windows); sessions closed after 5 seconds of silence. The pattern each time: an input class, a state class, an output class, and a function that reads the state, updates it from the new events, then keeps, emits or removes it. Check `hasTimedOut` first.

**Since the book:** Python has `applyInPandasWithState` and, in Spark 4, `transformWithState`. Session windows are built in (`session_window`). For large state use the RocksDB state store.

## Lab
`./run.ps1 27`. Three small files arrive one after another. With a 10-minute watermark, the event at 12:21 moves the limit to 12:11. The late event at 12:13 is still counted; the one at 12:03 is thrown away, and the progress report counts it as dropped.

## Questions
1. Watermark 10 minutes, latest event seen 12:25. An event stamped 12:12 arrives. What can you say?
2. Why does append mode show nothing for the newest window?
3. A dedup stream's memory grows every day. What is missing?
4. No new data for an hour. Why has an event-time time-out not fired?

## Answers
1. It is older than the watermark (12:15), so Spark is allowed to drop it. It is not guaranteed to be dropped.
2. The window is not final until the watermark passes its end.
3. A watermark (with the event time among the dedup columns).
4. The watermark only advances when newer events arrive.
