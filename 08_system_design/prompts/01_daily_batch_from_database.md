# Nightly load from a production database
An orders database (Postgres, 200 GB, growing 2 GB a day) must be available for analytics by 07:00. Queries must not slow the application down. Rows are updated and occasionally deleted.

## Model answer
**Ask first:** freshness needed, can we read the write-ahead log, is there a reliable `updated_at`, how must deletes appear?

**Design:** log-based change data capture (for example Debezium) → Kafka or files → bronze Delta (append only) → MERGE into silver by primary key → gold aggregates.

- Why CDC: an `updated_at` query misses hard deletes and rows changed without touching the column, and it adds load.
- Order changes by log position, not wall-clock time; keep only the latest change per key in each batch before MERGE.
- Initial load: a snapshot from a replica, then apply the log from the snapshot's position.
- Recovery: bronze is replayable; MERGE makes re-runs safe.
- Monitor: replication lag, unconsumed log size on the source, row counts and checksums against the source.

**Cheaper alternative:** nightly incremental query on a read replica, if deletes are soft and a day's delay is fine.
