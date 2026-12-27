# 09 — Storage: Parquet, Delta and file layout

## Parquet
Columnar and compressed. Data is stored in **row groups**, each with per-column statistics such as min and max, so readers can skip columns and row groups.

## Delta Lake
Parquet files plus a transaction log (`_delta_log`). The log gives atomic commits, time travel, schema enforcement and file-level statistics for skipping.

## Layout matters
- **Small files:** each adds listing, opening and scheduling cost. Fix with `OPTIMIZE`.
- **Partitioning:** good for low-cardinality columns you filter on. Too many values creates many tiny files.
- **Clustering / Z-order:** co-locates related values so more files are skipped.
- **VACUUM** removes old unreferenced files and limits how far back you can time travel.

## Lab
`./run.ps1 09`. The same rows as 200 files and as 1 file differ in size and read time. `OPTIMIZE` adds a new table version; the old files remain until vacuumed.

## Questions
1. Why not partition by `user_id`?
2. How does min/max skipping fail on randomly ordered data?
3. What happens to a concurrent reader during an overwrite of a Delta table?
