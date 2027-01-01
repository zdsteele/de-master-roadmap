# 09 — Storage: Parquet, Delta and file layout

## Parquet
📖 Learning Spark: [p. 97–100](/books/learning_spark#page=121)

Columnar and compressed. Data is stored in **row groups**, each with per-column statistics such as min and max, so readers can skip columns and row groups.

## Delta Lake
📖 Learning Spark: [p. 273–284](/books/learning_spark#page=297)

Parquet files plus a transaction log (`_delta_log`). The log gives atomic commits, time travel, schema enforcement and file-level statistics for skipping.

## Layout matters
- **Small files:** each adds listing, opening and scheduling cost. Fix with `OPTIMIZE`.
- **Partitioning:** good for low-cardinality columns you filter on. Too many values creates many tiny files.
- **Clustering / Z-order:** co-locates related values so more files are skipped.
- **VACUUM** removes old unreferenced files and limits how far back you can time travel.

## The reader and writer APIs
📖 Learning Spark: [p. 94–96](/books/learning_spark#page=118)

📖 In the book: [p. 160–163](/books/spark_definitive_guide#page=160)

```python
spark.read.format("csv").option("mode", "FAILFAST").schema(s).load(path)
df.write.format("parquet").mode("overwrite").partitionBy("date").save(path)
```
Spark's core sources are CSV, JSON, Parquet, ORC, JDBC and text. Parquet is the default.

**Read modes** (bad records): `permissive` (default: NULLs, with the raw line in `_corrupt_record`), `dropMalformed`, `failFast`.
**Save modes** (target exists): `errorIfExists` (default), `append`, `overwrite`, `ignore`.

## CSV and JSON
📖 Learning Spark: [p. 100–104](/books/learning_spark#page=124)

📖 In the book: [p. 163–170](/books/spark_definitive_guide#page=163)

CSV is the trickiest format. Set `header`, `sep`, `quote`, `escape`, `nullValue`, `dateFormat`, `multiLine` and give a schema. A schema that does not match the file is only noticed when a job runs, not when the DataFrame is defined, because reading is lazy. (Without `FAILFAST`, a wrong type silently becomes NULL.)

JSON means **one object per line**, which can be appended to and split. `multiLine` reads a whole document but cannot be split.

## Parquet and ORC
📖 In the book: [p. 170–173](/books/spark_definitive_guide#page=170)

Columnar, compressed, self-describing, and they keep nested types (CSV cannot hold arrays or maps). Parquet suits Spark; ORC suits Hive. `mergeSchema` combines files whose columns were added over time, at a cost.

## JDBC databases
📖 In the book: [p. 173–181](/books/spark_definitive_guide#page=173)

```python
(spark.read.format("jdbc").option("url", url).option("dbtable", "schema.table")
      .option("user", u).option("password", p)
      .option("partitionColumn", "id").option("lowerBound", 1).option("upperBound", 1_000_000)
      .option("numPartitions", 10).option("fetchsize", 10000).load())
```
This is the part people get wrong:

- **By default it is one partition and one connection**, however big the table.
- The four partitioning options go together. The bounds only **set the stride**; they filter nothing, so rows outside them land in the first or last partition. A skewed column gives skewed tasks.
- `numPartitions` also caps concurrent connections, so it protects the database.
- Spark **pushes filters down** (see `PushedFilters`), but not every function. To run a query in the database, pass it as `dbtable`: `"(SELECT ...) AS t"` (or the `query` option).
- A list of `predicates` makes one partition per predicate. If they overlap you get **duplicate rows**.
- `truncate=true` with overwrite keeps the table and its indexes instead of dropping it.

Never put a password in code or a repo; use a secret store.

## Text files
📖 In the book: [p. 181–182](/books/spark_definitive_guide#page=181)

One row per line, in a single `value` column. Writing text needs exactly one string column (plus any partition columns).

## Parallel reads and writes, splittable formats
📖 In the book: [p. 182–183](/books/spark_definitive_guide#page=182)

A splittable file can be read by several tasks at once. A gzipped CSV or JSON **cannot**: one file, one task. Parquet with gzip or snappy stays splittable because compression is applied inside the row groups. When writing, you get **one file per partition**, inside a folder.

## Partitioning, bucketing, file size
📖 In the book: [p. 183–185](/books/spark_definitive_guide#page=183)

- `partitionBy(col)` writes one folder per value so readers can skip folders. Use low-cardinality columns that are filtered often, such as date.
- `bucketBy(n, col).saveAsTable(...)` hashes rows into a fixed number of buckets, so later joins and groupings on that column can skip the shuffle. Managed tables only.
- Many small files hurt (metadata, listing, opening). Very large ones can too. `maxRecordsPerFile` caps file size.

## Choosing a format
📖 Course slides: [Hadoop file formats, p. 1–4](/books/slides_file_formats#page=1)

| Format | Layout | Good for | Watch out for |
|---|---|---|---|
| CSV, JSON | text, by row | exchanging data with other systems | large, slow to parse, weak types |
| Avro | binary, by row, schema inside | write-heavy pipelines and Kafka messages; columns that change over time | reading a few columns still reads whole rows |
| Parquet | binary, by column | analytics; Spark's default | costs more to write |
| ORC | binary, by column | Hive-based systems | less common outside Hive |

Compression is a trade between size and CPU. **gzip** is small and slow. **snappy** and **lz4** are fast and larger. **zstd** is a good balance. **bzip2** can be split but is very slow. Inside Parquet or ORC the codec does not affect splitting; on a plain text file it does.

If your input is a few large files that cannot be split, one task reads each. A `repartition` straight after reading costs a shuffle and gives every later step all your cores: one of the few times an extra shuffle pays.

## Lab
`./run.ps1 09`. The same rows as 200 files and as 1 file differ in size and read time. `OPTIMIZE` adds a new table version; the old files remain until vacuumed. The last part reads one file each of three kinds: plain CSV splits into many tasks, gzipped CSV into one, gzipped Parquet into many.

## Questions
1. Why not partition by `user_id`?
2. How does min/max skipping fail on randomly ordered data?
3. What happens to a concurrent reader during an overwrite of a Delta table?
