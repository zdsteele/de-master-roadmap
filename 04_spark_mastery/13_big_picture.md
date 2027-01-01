# 13 — What Spark is, and a tour of its tools

## What Spark is
📖 Learning Spark: [p. 4–6](/books/learning_spark#page=28)

📖 In the book: [p. 12–14](/books/spark_definitive_guide#page=12)

📖 Course slides: [Spark basics, p. 5–19](/books/slides_spark_basics#page=5)

Spark is a **unified computing engine** plus a **set of libraries** for processing data in parallel on a cluster. Each word matters:

- **Unified**: one engine and one style of code for SQL, ETL, streaming and machine learning. Because one engine sees the whole program, it can combine steps (load with SQL, then score a model, in a single scan).
- **Computing engine**: Spark computes, it does **not** store. Data stays in S3, Azure Storage, HDFS, Cassandra, Kafka and so on. Moving data is expensive, so Spark goes to it. This is the big difference from Hadoop, which tied storage (HDFS) to compute (MapReduce).
- **Libraries**: Spark SQL, MLlib, Structured Streaming (and the older Spark Streaming), GraphX, plus third-party packages.

## Why it exists
📖 Learning Spark: [p. 1–4](/books/learning_spark#page=25)

📖 In the book: [p. 14–17](/books/spark_definitive_guide#page=14)

Around 2005 processors stopped getting faster and started getting more cores instead. Data kept getting cheaper to collect and store. So work had to be split across many cores and machines.

Spark began at UC Berkeley in 2009. MapReduce ran each pass over the data as a separate job that reloaded everything from disk, which made multi-pass work (machine learning, interactive queries) painfully slow. Spark's answer: describe a multi-step computation once and share data **in memory** between the steps. Shark (SQL on Spark) led to Spark SQL, then DataFrames and Structured Streaming, the "structured APIs" that most of this book is about.

## Running it
📖 In the book: [p. 17–19](/books/spark_definitive_guide#page=17)

The shells are `pyspark`, `spark-shell` (Scala) and `spark-sql`. In a shell, `spark` already exists. In your own program you create it:

```python
spark = SparkSession.builder.appName("etl").getOrCreate()
```

Spark itself is written in Scala and runs on the JVM, so every machine needs Java. **Local mode** (`local[4]`) runs everything in one process on your computer, which is perfect for learning.

**Since the book:** Spark 4.0 needs Java 17 or newer and Python 3.9 or newer, and `pip install pyspark` is the normal way to get it. Databricks Community Edition became Free Edition. Mesos support was removed in Spark 4.0; the cluster managers today are standalone, YARN and Kubernetes.

## The toolset in one pass
📖 Learning Spark: [p. 6–10](/books/learning_spark#page=30)

📖 In the book: [p. 39–41](/books/spark_definitive_guide#page=39)

`spark-submit` sends your program to a cluster. It takes `--master` (where to run), resource settings, your file and its arguments. The same program moves from your laptop to a cluster by changing `--master`.

```
spark-submit --master local ./examples/src/main/python/pi.py 10
```

## Datasets, streaming, ML, RDDs, R
📖 In the book: [p. 41–53](/books/spark_definitive_guide#page=41)

- **Datasets** (p. 41): typed DataFrames for Scala and Java only. Python has none.
- **Structured Streaming** (p. 42–46): the same DataFrame code, with `readStream` and `writeStream` instead of `read` and `write`.
- **MLlib** (p. 46–51): data must become numeric vectors first. An **estimator** is `fit` on data and returns a **transformer** (the model), and these chain into a **Pipeline**.
- **RDDs** (p. 51–52): the low-level layer everything compiles down to. Use DataFrames unless you have a specific reason not to.
- **SparkR and packages** (p. 52–53).

The streaming example is worth reading closely:

```python
static = (spark.read.format("csv").option("header", "true")
          .option("inferSchema", "true").load("/data/retail-data/by-day/*.csv"))

stream = (spark.readStream.schema(static.schema)          # a stream needs the schema up front
          .option("maxFilesPerTrigger", 1)                # one file at a time, to imitate arriving data
          .format("csv").option("header", "true").load("/data/retail-data/by-day/*.csv"))

(stream.selectExpr("CustomerId", "UnitPrice * Quantity AS total_cost", "InvoiceDate")
       .groupBy(col("CustomerId"), window(col("InvoiceDate"), "1 day"))
       .sum("total_cost")
       .writeStream.format("memory").queryName("customer_purchases")
       .outputMode("complete").start())
```
The window is on **event time** (when the sale happened), not on when Spark read it. The `memory` and `console` sinks are for learning and debugging, never for production.

## Questions
1. Spark is a "computing engine". What does it deliberately not do, and why?
2. What was wrong with MapReduce for work that passes over the data many times?
3. What two changes turn a batch read and write into a streaming one?
4. Why does the streaming read need a schema, when the batch read could infer one?

## Answers
1. It does not store data long term. Data already lives in many systems and is expensive to move, so Spark computes over it where it is.
2. Every pass was a separate job that reloaded the data from disk. Spark shares data in memory between steps.
3. `readStream` instead of `read`, and `writeStream...start()` instead of a write or an action.
4. Inference has to look at the data. A stream's data has not all arrived, so you say up front what it looks like, which also stops the types changing under a running job.
