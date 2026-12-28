# Spark Mastery

A course on how Apache Spark works underneath, using the local cluster in [`../05_lakehouse/stage1_cluster`](../05_lakehouse/stage1_cluster) (Spark 4.0.1, Delta 4.0.1). Databricks runs the same engine ideas with more of them hidden; learn them here where you can see them.

## How to study a lesson
1. Read the lesson.
2. **Predict** what the lab will print.
3. Run it: `./run.ps1 01` (add `-Hold 300` to explore http://localhost:4040, `-Cluster` to use 3 workers).
4. Explain any difference between your prediction and the result.
5. Answer the questions without notes.

## Lessons
| # | Lesson | Lab |
|---|---|---|
| 01 | [Architecture and the execution model](01_execution_model.md) | lab01 |
| 02 | [The JVM and Spark memory](02_jvm_and_memory.md) | lab02 |
| 03 | [Partitions and shuffles](03_partitions_and_shuffles.md) | lab03 |
| 04 | [Catalyst, Tungsten and reading plans](04_catalyst_and_plans.md) | lab04 |
| 05 | [Join strategies](05_joins.md) | lab05 |
| 06 | [Skew and Adaptive Query Execution](06_skew_and_aqe.md) | lab06 |
| 07 | [Caching and spill](07_caching_and_spill.md) | lab07 |
| 08 | [PySpark and the Python boundary](08_pyspark_boundary.md) | lab08 |
| 09 | [Storage: Parquet, Delta and file layout](09_storage_and_delta.md) | lab09 |
| 10 | [Structured Streaming](10_structured_streaming.md) | lab10 |
| 11 | [Tuning playbook, and what Databricks hides](11_tuning_and_databricks.md) | — |
| 12 | [Cluster sizing: nodes and executors](12_cluster_sizing.md) | — |

## A note on timings
The data is small and every "node" shares one computer. Treat timings as hints, run them more than once (the first run includes JVM warm-up), and trust **plans, task counts and shuffle metrics** more than seconds.
