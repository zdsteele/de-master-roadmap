# Answers (read AFTER trying the quiz)
Written from general platform knowledge — confirm details (names of settings/defaults) in current docs, as Databricks changes things.

1. A **job cluster** (or serverless jobs compute): created for the run and terminated after — cheaper (job-compute pricing), isolated, reproducible. All-purpose clusters are for interactive work, cost more and are shared state.
2. Photon is a vectorised native query engine speeding SQL/DataFrame work (scans, joins, aggregations, Delta/Parquet). Least benefit: Python UDF-heavy or non-Spark-SQL code, tiny data.
3. A view is a persisted object in a catalog/schema (needs permissions, survives sessions). A temp view lives only in the current Spark session (cleared when it ends); global temp views live in a cluster-wide `global_temp` schema.
4. `SELECT * FROM t VERSION AS OF n` / `TIMESTAMP AS OF`, or `DESCRIBE HISTORY` to find the version, or read with `versionAsOf`. Put back with `RESTORE TABLE t TO VERSION AS OF n`.
5. Deletes data files no longer referenced by the latest version and older than the retention period (default 7 days). Lowering it can delete files a running stream/reader or a time-travel query still needs (the check `retentionDurationCheck` exists to stop that).
6. OPTIMIZE compacts small files into larger ones. ZORDER additionally co-locates rows by the column(s) so min/max stats let queries skip files; helps filters on high-cardinality columns, little help if the column isn't filtered on, or the data is already one file/clustered. (Liquid clustering is the newer, incremental alternative.)
7. Deletion vectors mark rows as deleted/updated in a side file so DELETE/UPDATE/MERGE don't rewrite whole parquet files immediately — reduces write amplification; compaction later materialises them.
8. `add`/`remove` file actions (with stats), `metaData` (schema, partitioning, properties), `protocol` (reader/writer versions), `commitInfo` (operation, metrics). Readers use the `_last_checkpoint` file / checkpoint parquet plus later JSON commits.
9. `mergeSchema` (option on write, or `autoMerge` config); by default Delta enforces the table schema and rejects the mismatching write.
10. CDF records row-level changes (`delta.enableChangeDataFeed = true`). Reading adds `_change_type` (insert / update_preimage / update_postimage / delete), `_commit_version`, `_commit_timestamp`.
11. `MERGE INTO t USING s ON t.id = s.id WHEN MATCHED AND s.op = 'D' THEN DELETE WHEN MATCHED THEN UPDATE SET * WHEN NOT MATCHED AND s.op <> 'D' THEN INSERT *`.
12. `COPY INTO` is an idempotent SQL batch command that skips files it already loaded (tracked in the target table's metadata); Auto Loader is a streaming source with a checkpoint (file discovery state) that scales to millions of files and handles schema evolution. `COPY INTO` is simpler for small/occasional loads.
13. In ANSI mode it **raises an error**. Use `try_cast` (returns NULL).
14. A NULL in the subquery makes `x NOT IN (…)` evaluate to NULL (never true). Use `NOT EXISTS` / anti join, or filter NULLs out of the subquery.
15. `explode` / `posexplode` drop rows with empty or NULL arrays; `explode_outer` / `posexplode_outer` keep them with NULL.
16. The checkpoint location (offsets + commits + state + source metadata). A new checkpoint = the stream starts over as a new query (reprocesses from its starting point), and the old checkpoint's progress is ignored.
17. `availableNow` processes everything currently available (possibly in several micro-batches) then stops — incremental batch with checkpoint semantics; a continuous stream keeps running and polling.
18. A Delta source only supports append-only commits; an UPDATE/DELETE/MERGE commit makes the stream fail (DELTA_SOURCE_TABLE_IGNORE_CHANGES). Hatches: `skipChangeCommits` (skips those commits — downstream silently misses the changes) or restart with a fresh checkpoint (reprocess everything). Better: read Change Data Feed.
19. Watermark = max event time seen − allowed lateness. Stateful operators drop events older than the watermark (no error) and purge state older than it; append-mode windows emit once the watermark passes the window end.
20. `cloudFiles` format (`spark.readStream.format("cloudFiles")`). It tracks discovered files incrementally (directory listing incrementally or cloud file-notification events) instead of re-listing everything, with checkpointed state.
21. `schemaLocation` stores the inferred schema and its evolution history. The rescued data column (`_rescued_data`) captures fields that didn't match the schema instead of dropping them or failing.
22. Streaming table: incremental processing of append-only streaming sources. Materialized view: result of a query over source tables, refreshed (incrementally when possible) — it may recompute.
23. `expect` (warn) keeps bad rows and records metrics; `expect_or_drop` removes them; `expect_or_fail` stops the update.
24. Full refresh resets the table's checkpoint and clears the data, then reprocesses all source history. If the source no longer holds old data (retention/vacuum), that history is **lost** for good. Also expensive: cost scales with total history.
25. Repair run re-runs only the failed task(s) and the tasks downstream of them, reusing successful upstream results.
26. In a secret scope / secrets manager; the notebook reads it with `dbutils.secrets.get(scope, key)` — values are redacted in output.
27. Bundles keep job/pipeline definitions as code in Git: reviewable, repeatable across dev/stg/prod, deployable via CI, no UI drift.
28. `catalog.schema.table`. Other schema-level objects: views, volumes, functions, registered models.
29. Managed: Databricks owns the files — dropping the table deletes data (subject to retention). External: only metadata is dropped; files stay at their location.
30. `SELECT` on the table, plus `USE CATALOG` on the catalog and `USE SCHEMA` on the schema (privileges are checked down the hierarchy).
