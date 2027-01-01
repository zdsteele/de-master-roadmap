# 23 — Writing, testing and launching applications

## The three kinds of application
📖 In the book: [p. 267–272](/books/spark_definitive_guide#page=267)

An application is your code plus a cluster.

- **Scala or Java:** a project built with sbt or Maven, giving a JAR with a `main` method; `spark-submit --class ... app.jar`. An "uber-jar" bundles dependencies, which is simple but can cause version conflicts.
- **Python:** no build step. A script that creates the session, submitted directly. Ship your other modules with `--py-files` (.py, .zip).

```python
if __name__ == "__main__":
    from pyspark.sql import SparkSession
    spark = SparkSession.builder.appName("Word Count").getOrCreate()
    print(spark.range(5000).where("id > 500").selectExpr("sum(id)").collect())
```
Leave `master` out of the code, so the same script runs on your laptop and on a cluster (the book hard-codes it for the demo).

## Testing
📖 In the book: [p. 272–274](/books/spark_definitive_guide#page=272)

The book's principles: be resilient to **input data** that changes; test your **business logic**, not Spark itself; and control your **output** (schema, completeness, atomicity), because other pipelines read it.

The tactics that make that possible:

- Write transformations as functions that **take and return DataFrames**. Read and write at the edges. Then a test needs no real source.
- Create one SparkSession and **pass it in** (in pytest, a session-scoped fixture with `local[2]`).
- Document each function's input and output columns.
- Never let tests touch production data.

```python
def latest_per_key(df):                 # pure logic, easy to test
    w = Window.partitionBy("id").orderBy(F.desc("ts"))
    return df.withColumn("n", F.row_number().over(w)).where("n = 1").drop("n")
```
**Since the book:** `pyspark.testing.assertDataFrameEqual` (3.5+) compares results for you.

## Which API and language
📖 In the book: [p. 273–274](/books/spark_definitive_guide#page=273)

Choose by what your team maintains well. Datasets give compile-time types; RDDs are for special control only.

## Development flow and spark-submit
📖 Learning Spark: [p. 34–42](/books/learning_spark#page=58)

📖 In the book: [p. 274–278](/books/spark_definitive_guide#page=274)

Explore in a notebook or shell, move what works into a package, run production with `spark-submit`.

| Option | Sets |
|---|---|
| `--master` | `spark://host:7077`, `yarn`, `k8s://...`, `local[*]` |
| `--deploy-mode` | `client` (default) or `cluster` |
| `--conf k=v` | any setting |
| `--py-files`, `--jars`, `--packages`, `--files` | extra code, JARs, Maven packages, files |
| `--driver-memory`, `--executor-memory` | default 1 GB each |
| `--executor-cores`, `--total-executor-cores`, `--num-executors` | parallelism (the last is for YARN/Kubernetes) |
| `--supervise` | restart a failed driver (standalone cluster mode) |

In production prefer cluster mode, or a driver close to the executors.

## Configuration
📖 In the book: [p. 278–283](/books/spark_definitive_guide#page=278)

Three places: **Spark properties** (`SparkConf`, `--conf`, `conf/spark-defaults.conf`), **environment variables** (`conf/spark-env.sh`, e.g. `PYSPARK_PYTHON`), and **logging** (`log4j2.properties` today).

Useful ones: `spark.app.name`, `spark.driver.memory`, `spark.executor.memory`, `spark.executor.cores`, `spark.driver.maxResultSize` (1 GB; stops a huge `collect` killing the driver), `spark.sql.files.maxPartitionBytes`. Durations look like `25ms`, `5s`, `10m`, `3h`.

**Gotcha:** in client mode the driver JVM is already running when your code starts, so setting `spark.driver.memory` in code does nothing. Use `--driver-memory`. The UI's **Environment** tab shows what actually applied.

## Several jobs at once
📖 In the book: [p. 283–284](/books/spark_definitive_guide#page=283)

Actions submitted from different threads run concurrently. The default scheduler is **FIFO**: a big job can starve small ones. `spark.scheduler.mode=FAIR` shares cores round-robin, and pools give some work priority (`sc.setLocalProperty("spark.scheduler.pool", "pool1")`).

## Questions
1. How should a transformation be written so it can be tested without a database?
2. You set driver memory in the code and nothing changed. Why?
3. Small queries wait behind a long job in a shared application. What do you change?

## Answers
1. As a function from DataFrame to DataFrame, with reading and writing kept outside it.
2. The driver JVM had already started. Set it with `--driver-memory` or in `spark-defaults.conf`.
3. Turn on the FAIR scheduler, with pools if some work matters more.
