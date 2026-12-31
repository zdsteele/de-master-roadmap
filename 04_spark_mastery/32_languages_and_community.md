# 32 — PySpark, R, and the ecosystem

## PySpark
📖 In the book: [p. 524–525](/books/spark_definitive_guide#page=524)

With DataFrames and SQL, PySpark runs about as fast as Scala, because the work happens in the JVM. **UDFs** and **RDDs** pay to move data between Python and the JVM. A common pattern: heavy lifting in Spark, then `toPandas()` on a **small** result.

```python
spark.createDataFrame(pandas_df)        # pandas -> Spark
spark_df.limit(1000).toPandas()         # Spark -> pandas (lands on the driver)
```
**Since the book:** vectorized (pandas) UDFs shipped, Arrow speeds up both conversions, and the pandas API on Spark (`pyspark.pandas`) runs pandas-style code across the cluster.

## SparkR
📖 In the book: [p. 525–532](/books/spark_definitive_guide#page=525)

An R front end with a DataFrame API like `data.frame`, but lazy, without row indexing, and with no RDDs. It masks some base R functions (`filter`, `sample`): call `base::sample` to be explicit. MLlib is available through `spark.glm` and friends. User functions: `spark.lapply` (parameter list), `dapply` (per partition), `gapply` (per group).

**Since the book:** SparkR is **deprecated** in Spark 4.0.

## sparklyr
📖 In the book: [p. 533–536](/books/spark_definitive_guide#page=533)

RStudio's package: the same `dplyr` code runs on Spark. `spark_connect()` replaces the session; less of Spark is exposed. SQL goes through `DBI`.

## Ecosystem and community
📖 In the book: [p. 537–540](/books/spark_definitive_guide#page=537)

**Packages** add connectors and libraries (Cassandra, Redshift, BigQuery, Avro, GraphFrames), added as build dependencies or at run time:

```bash
spark-submit --packages group:artifact:version app.py
```
XGBoost and others build on Spark. Community: the website, mailing lists, improvement proposals, summits and meetups.

**Since the book:** packages come from **Maven Central** (the old `spark-packages` Bintray repository is gone), Avro is built in as `spark-avro`, the summit is now the Data + AI Summit, and the big ecosystem pieces are table formats: **Delta Lake**, Iceberg, Hudi.

## Where the book ends
You have now covered every chapter. What it predates, and this track and the Delta Lake track add: Adaptive Query Execution, the current memory and join behaviour, Delta Lake, Spark Connect and Kubernetes.

## Questions
1. Why can PySpark DataFrame code match Scala speed?
2. You call `toPandas()` on 500 million rows. What happens?
3. How do you add a connector when launching a job?

## Answers
1. Python only builds the plan; the JVM executes it.
2. Everything is collected to the driver, which runs out of memory (or hits `maxResultSize`).
3. `--packages` with its Maven coordinates (or `--jars`).
