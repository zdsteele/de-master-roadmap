# 01 — Architecture and the execution model

## The pieces
| Piece | What it is | In this lab |
|---|---|---|
| **Driver** | The JVM that holds your `SparkSession`, builds plans and schedules tasks | runs in the `spark-master` container |
| **Cluster manager** | Hands out resources (standalone, YARN, Kubernetes) | standalone master |
| **Worker** | A machine (here, a container) that offers cores and memory | `spark-worker-1..3` |
| **Executor** | A JVM on a worker that runs tasks and holds cached data | one per worker |

With `local[2]` there are no separate executors: the driver JVM runs tasks on 2 threads.

## From code to tasks
- **Transformations** (`select`, `filter`, `groupBy`) only build a logical plan.
- An **action** (`collect`, `count`, `write`) submits one or more **jobs**.
- A job splits into **stages** wherever data must move between partitions (a shuffle).
- A stage has one **task** per partition. A task runs on one core.

Steps with no data movement (**narrow**: filter, select) are pipelined into one stage. **Wide** steps (groupBy, join, distinct, repartition) usually need a shuffle.

## Scheduling
The **DAG scheduler** turns the plan's dependency graph into stages. The **task scheduler** sends tasks to free cores, preferring ones close to the data. A failed task is retried (4 attempts by default). Lost partitions are rebuilt from **lineage**, the recorded steps that produced them. That is why Spark can tolerate failures without copying every intermediate result.

## Lab
`./run.ps1 01`. No job exists until `collect()`. You should see two stages: 4 tasks (the input partitions), then 6 (`spark.sql.shuffle.partitions` in this cluster's config). `Exchange` in the plan marks the boundary.

## Questions
1. Why does `filter` not create a new stage?
2. A stage has 200 tasks and you have 8 cores. What happens?
3. An executor dies halfway through a job. What has to be redone?
