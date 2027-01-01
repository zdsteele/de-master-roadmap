# Spark Mastery

A course on how Apache Spark works underneath, using the local cluster in [`../05_lakehouse/spark_cluster`](../05_lakehouse/spark_cluster) (Spark 4.0.1, Delta 4.0.1). Databricks runs the same engine ideas with more of them hidden; learn them here where you can see them.

## How to study a lesson
1. Read the lesson.
2. **Predict** what the lab will print.
3. Run it: `./run.ps1 01` (add `-Hold 300` to explore http://localhost:4040, `-Cluster` to use 3 workers).
4. Explain any difference between your prediction and the result.
5. Answer the questions without notes.

## Lessons
In the order of *Spark: The Definitive Guide*, which they cover chapter by chapter, with page links that open in the study app. "Since the book" notes mark what changed after 2018. A file's number is only its name.

| Order | Lesson | Lab |
|---|---|---|
| 1 | [What Spark is, and a tour of its tools](13_big_picture.md) | — |
| 2 | [Architecture and the execution model](01_execution_model.md) | lab01 |
| 3 | [DataFrames: schemas, columns, rows and the basic operations](14_structured_apis.md) | — |
| 4 | [Catalyst, Tungsten and reading plans](04_catalyst_and_plans.md) | lab04 |
| 5 | [Working with data types: booleans, numbers, strings, dates, nulls, nested data](15_data_types.md) | — |
| 6 | [PySpark and the Python boundary](08_pyspark_boundary.md) | lab08 |
| 7 | [Aggregations and window functions](16_aggregations.md) | — |
| 8 | [Join strategies](05_joins.md) | lab05 |
| 9 | [Storage: Parquet, Delta and file layout](09_storage_and_delta.md) | lab09 |
| 10 | [Spark SQL: tables, views, the catalog and the metastore](17_spark_sql.md) | — |
| 11 | [Datasets (Scala and Java), and why they matter to a Python user](18_datasets.md) | — |
| 12 | [RDDs: the layer underneath](19_rdds.md) | lab19 |
| 13 | [Key-value RDDs, shuffles by hand, partitioners and serialization](20_advanced_rdds.md) | lab20 |
| 14 | [Broadcast variables and accumulators](21_shared_variables.md) | lab21 |
| 15 | [How Spark runs on a cluster](22_on_a_cluster.md) | — |
| 16 | [Writing, testing and launching applications](23_applications.md) | — |
| 17 | [Deploying Spark](24_deploying.md) | — |
| 18 | [Cluster sizing: nodes and executors](12_cluster_sizing.md) | — |
| 19 | [Monitoring, the Spark UI and debugging](25_monitoring.md) | — |
| 20 | [Partitions and shuffles](03_partitions_and_shuffles.md) | lab03 |
| 21 | [The JVM and Spark memory](02_jvm_and_memory.md) | lab02 |
| 22 | [Caching and spill](07_caching_and_spill.md) | lab07 |
| 23 | [Skew and Adaptive Query Execution](06_skew_and_aqe.md) | lab06 |
| 24 | [Tuning playbook, and what Databricks hides](11_tuning_and_databricks.md) | — |
| 25 | [Stream processing: the ideas](26_stream_fundamentals.md) | — |
| 26 | [Structured Streaming](10_structured_streaming.md) | lab10 |
| 27 | [Event time, windows, watermarks and state](27_event_time_and_state.md) | lab27 |
| 28 | [Streaming in production](28_streaming_in_production.md) | — |
| 29 | [Machine learning in Spark: the workflow and feature engineering](29_ml_and_features.md) | — |
| 30 | [Classification, regression and recommendation](30_supervised_models.md) | — |
| 31 | [Clustering, graphs and deep learning](31_clustering_graphs_deep_learning.md) | — |
| 32 | [PySpark, R, and the ecosystem](32_languages_and_community.md) | — |

## A note on timings
The data is small and every "node" shares one computer. Treat timings as hints, run them more than once (the first run includes JVM warm-up), and trust **plans, task counts and shuffle metrics** more than seconds.
