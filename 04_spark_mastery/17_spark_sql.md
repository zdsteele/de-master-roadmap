# 17 — Spark SQL: tables, views, the catalog and the metastore

## What it is
📖 Learning Spark: [p. 83–85](/books/learning_spark#page=107)

📖 In the book: [p. 186–188](/books/spark_definitive_guide#page=186)

Spark SQL runs SQL over tables and views, with the same engine as DataFrames. It follows ANSI SQL and HiveQL. It is built for **analytics (OLAP)**, not fast single-row transactions.

A **Hive metastore** keeps table definitions between sessions, so many users and jobs see the same tables. Settings `spark.sql.hive.metastore.version` and `.jars` point Spark at an existing one.

## Ways to run SQL
📖 Learning Spark: [p. 119–122](/books/learning_spark#page=143)

📖 In the book: [p. 188–190](/books/spark_definitive_guide#page=188)

```python
spark.sql("SELECT 1 + 1").show()                        # lazy, returns a DataFrame
df.createOrReplaceTempView("v"); spark.sql("SELECT * FROM v").where("x > 10")
```
Also the `spark-sql` shell, and the **Thrift JDBC/ODBC server** (`start-thriftserver.sh`, port 10000) so BI tools such as Tableau can query Spark. Test it with `beeline`.

## Catalog, managed and unmanaged tables
📖 Learning Spark: [p. 89–93](/books/learning_spark#page=113)

📖 In the book: [p. 190–193](/books/spark_definitive_guide#page=190)

The **catalog** holds the metadata: databases, tables, views, functions (`spark.catalog.listTables()`).

| | Who owns the files | `DROP TABLE` |
|---|---|---|
| **Managed** (`saveAsTable`, `CREATE TABLE` without a path) | Spark | deletes **data and definition** |
| **Unmanaged / external** (with a `path` or `LOCATION`) | you | deletes only the definition |

```sql
CREATE TABLE flights (DEST_COUNTRY_NAME STRING, ORIGIN_COUNTRY_NAME STRING, count LONG)
USING json OPTIONS (path '/data/flight-data/json/2015-summary.json');
CREATE TABLE IF NOT EXISTS t2 USING parquet PARTITIONED BY (DEST_COUNTRY_NAME) AS SELECT * FROM flights;
```
Always say `USING`; without it you can get a slow Hive SerDe table.

## Insert, describe, refresh, drop, cache
📖 In the book: [p. 193–194](/books/spark_definitive_guide#page=193)

```sql
INSERT INTO t2 SELECT * FROM flights;
DESCRIBE TABLE flights;      SHOW PARTITIONS t2;
REFRESH TABLE t2;            -- forget cached file lists after files changed outside Spark
MSCK REPAIR TABLE t2;        -- register partition folders someone added by hand
DROP TABLE IF EXISTS t2;
CACHE TABLE flights;         UNCACHE TABLE flights;
```
`CACHE TABLE` in SQL is **eager** (it reads now); `df.cache()` is lazy.

## Views and databases
📖 In the book: [p. 194–197](/books/spark_definitive_guide#page=194)

A **view** is a saved query, not saved data: it runs when you query it, and its plan is identical to writing the query yourself.

| Kind | Lives |
|---|---|
| `CREATE VIEW` | in a database, across sessions |
| `CREATE TEMP VIEW` | this SparkSession |
| `CREATE GLOBAL TEMP VIEW` | the whole application, as `global_temp.name` |

`CREATE DATABASE db; USE db; SELECT current_database();` Changing database changes what an unqualified name means; write `db.table` in shared code.

## SELECT, CASE, nested data
📖 In the book: [p. 197–200](/books/spark_definitive_guide#page=197)

```sql
SELECT CASE WHEN dest = 'UNITED STATES' THEN 1 WHEN dest = 'Egypt' THEN 0 ELSE -1 END FROM t;
SELECT (DEST_COUNTRY_NAME, ORIGIN_COUNTRY_NAME) AS country, count FROM flights;   -- struct
SELECT country.* FROM nested;
SELECT dest, collect_list(count)[0], collect_set(origin) FROM flights GROUP BY dest;
SELECT explode(collected_counts), dest FROM flights_agg;                          -- array back to rows
```

## Functions and subqueries
📖 In the book: [p. 200–202](/books/spark_definitive_guide#page=200)

`SHOW FUNCTIONS LIKE "collect*"` and `DESCRIBE FUNCTION explode` are your manual. UDFs registered with `spark.udf.register` work in SQL.

Subqueries: **uncorrelated** ones can run on their own (`WHERE x IN (SELECT ...)`, or a scalar like `(SELECT max(count) FROM flights) AS maximum`). **Correlated** ones refer to the outer row:

```sql
SELECT * FROM flights f1
WHERE EXISTS (SELECT 1 FROM flights f2 WHERE f1.dest_country_name = f2.origin_country_name);
```

## Settings
📖 In the book: [p. 202–204](/books/spark_definitive_guide#page=202)

| Setting | Default | Meaning |
|---|---|---|
| `spark.sql.shuffle.partitions` | 200 | partitions after a shuffle |
| `spark.sql.autoBroadcastJoinThreshold` | 10 MB | broadcast tables smaller than this (-1 turns it off) |
| `spark.sql.files.maxPartitionBytes` | 128 MB | most data packed into one read partition |
| `spark.sql.files.openCostInBytes` | 4 MB | pretend cost of opening a file, when packing small ones |
| `spark.sql.broadcastTimeout` | 300 s | how long a broadcast may take |

`SET spark.sql.shuffle.partitions=20` changes one from SQL.

**Since the book:** tables can be updated in place with Delta or Iceberg (UPDATE, DELETE, MERGE), which the book calls not yet available. Spark 4.0 adds SQL-defined functions, SQL scripting and session variables, and ANSI mode on by default. Catalogs are now pluggable (`catalog.schema.table`), as in Unity Catalog.

## Questions
1. You drop a table and the files are still there. What kind was it?
2. What is the difference between a view and a table made with `CREATE TABLE AS SELECT`?
3. You copied a new `date=...` folder into a partitioned table's path and queries do not see it. What do you run?
4. How is `CACHE TABLE` different from `df.cache()`?

## Answers
1. Unmanaged (external): Spark only owned the definition.
2. A view stores the query and recomputes each time. CTAS stores the result as data, which does not follow later changes.
3. `MSCK REPAIR TABLE` (or `ALTER TABLE ... ADD PARTITION`).
4. `CACHE TABLE` materialises immediately. `df.cache()` waits for the first action.
