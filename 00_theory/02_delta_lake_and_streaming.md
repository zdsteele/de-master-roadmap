# 02 — Delta Lake & Structured Streaming (the production failure modes)
Labs: ex01–ex08 in `05_lakehouse/stage1_cluster/work/`.

## Delta Lake
* **Table = parquet files + `_delta_log/`.** Each commit is one JSON (`add`/`remove`/`metaData`/`protocol`/`commitInfo`); every ~10 commits a **checkpoint** parquet summarises state; `_last_checkpoint` points at it. Current state = checkpoint + later JSONs (see `tree(P/_delta_log)` in ex01).
* **ACID via optimistic concurrency:** writer reads version N, writes files, tries to commit N+1 with an atomic put-if-absent; conflict → check if the changes commute, else fail/retry. Why S3 needs special LogStore handling for multi-writer.
* **Copy-on-write:** UPDATE/DELETE/MERGE rewrite whole files (`remove` + `add` in the same commit, `dataChange=true`). **Deletion vectors** mark rows deleted without rewriting.
* **Time travel:** `versionAsOf` / `timestampAsOf`; `RESTORE`. Limited by `delta.logRetentionDuration` (log) and `delta.deletedFileRetentionDuration` + `VACUUM` (data files).
* **OPTIMIZE** compacts small files; **ZORDER BY** co-locates values for data skipping; **VACUUM** deletes unreferenced files older than retention (default 7 days; never below the longest-running reader/stream).
* **Data skipping:** per-file min/max/null counts for the first 32 columns in `add.stats`; filters prune files only if data is *clustered* on the column (ex07: random layout reads 16/16 files, clustered 1/16). Verify with the Spark UI scan metrics, not by assumption.
* **Schema:** enforcement on write, evolution (`mergeSchema`), column mapping, constraints. **CDF** (change data feed) exposes row-level changes.

## Structured Streaming
* **Micro-batch model:** each batch = (planned offsets) → process → commit to sink → record commit. Exactly-once = replayable source + idempotent/transactional sink + checkpoint.
* **Checkpoint dir** (`offsets/N` write-ahead plan, `commits/N` done marker, `sources/`, `state/`, `metadata`). Source offset for Delta = `(reservoirVersion, index, isStartingVersion)` in the *source's* log; for Kafka = `{topic:{partition:nextOffset}}`. Never share a checkpoint between queries; changing the query shape can make an old checkpoint invalid.
* **Triggers:** continuous micro-batch (default), `processingTime`, `availableNow` (batch-style, incremental — used throughout the lab), `once` (deprecated).
* **Delta as a streaming source** supports append-only commits. UPDATE/DELETE/MERGE on the source ⇒ `DELTA_SOURCE_TABLE_IGNORE_CHANGES` (ex02). Options: `skipChangeCommits` (silently ignores such commits — downstream goes stale!), `ignoreDeletes`, or read **CDF**.
* **Watermarks** (ex03): `max(event_time) − lateness`; computed at the end of a batch, applied to the next; stored in the checkpoint; **late rows older than it are dropped silently** by stateful operators; append-mode windows emit only after watermark passes window end; state is purged afterward. Trade-off: lateness ↔ state size ↔ latency.
* **Stateful ops:** window aggregation, `dropDuplicatesWithinWatermark`, stream-stream joins, `flatMapGroupsWithState`. State store: HDFS-backed vs RocksDB (large state).
* **foreachBatch + MERGE** = idempotent upserts into silver (ex08). Make the function idempotent because a batch can be retried.
* **Full refresh** (ex05): reset checkpoint **and** truncate target → reprocess all source history. Reset only the checkpoint ⇒ duplicates. Cost = total history; check source retention (vacuumed/expired data can't be replayed).
* **Observability:** `query.lastProgress` (inputRowsPerSecond, numInputRows, durations, `stateOperators.numRowsDroppedByWatermark`), streaming UI tab, alert on batch duration > trigger interval (falling behind).

## Declarative pipelines (DLT / Lakeflow / Spark Declarative Pipelines)
You declare datasets (streaming tables, materialized views) and the framework manages dependency order, checkpoints, retries, expectations, and **refresh vs full refresh**. Protect expensive tables from accidental reset. Stage 5 has a sketch; ex05 is the hand-rolled equivalent.

## Questions
1. Walk through what happens, file by file, when a stream restarts after a crash between `offsets/7` and `commits/7`.
2. Why can't a Delta streaming source tell an UPDATE's rewritten rows from new rows?
3. How do you detect late-data loss in production? Which metric? What would you compare it against?
4. Why must VACUUM retention exceed your stream's maximum downtime?
5. Design: Kafka → bronze → silver (dedup) → gold; where does each checkpoint live and what do you reset after a bug in silver logic?
