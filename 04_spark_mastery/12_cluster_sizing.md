# 12 — Cluster sizing: nodes and executors

## The picture
| Word | What it is | Kitchen version |
|---|---|---|
| **Node** | one computer (real or virtual) | a kitchen |
| **Executor** | a Spark process on a node, with its own memory and cores | a chef |
| **Core** | one thing an executor can do at a time | a hand |
| **Task** | the work on one partition; it needs one core | one dish |

So: **tasks running at once = executors × cores per executor**. With 6 executors of 5 cores, 30 partitions are worked on at a time. 300 partitions take 10 rounds.

The **driver** is separate: it plans the work and hands out tasks. It needs more memory only if you `collect()` big results or broadcast big tables.

## Where an executor's memory goes
| Part | Size | Used for |
|---|---|---|
| Heap (`spark.executor.memory`) | what you ask for | most of Spark's work |
| Overhead (`spark.executor.memoryOverhead`) | 10% of the heap, at least 384 MB, **added on top** | everything outside the heap, including Python workers |

The extra overhead is requested from YARN or Kubernetes. Of the heap, Spark keeps 300 MB aside, then gives **60%** of the rest (`spark.memory.fraction`) to *execution* (joins, sorts, grouping) and *storage* (cache). Half of that share is protected for cache.

**Your practice cluster:** 3 workers, 1 core each, 768 MB heap. That leaves about (768 − 300) × 0.6 = **280 MB** per executor for joins, sorts and cache. That is why it spills so easily.

## Splitting a node into executors (when you manage Spark yourself)
These are rules of thumb, not laws. Take a node with **16 cores and 64 GB**.

1. Leave 1 core and about 1 GB for the operating system: **15 cores, 63 GB**.
2. Aim for about **5 cores per executor**: 15 ÷ 5 = **3 executors**.
3. Split the memory: 63 ÷ 3 = **21 GB** per executor, overhead included.
4. Take the overhead back out: 21 ÷ 1.1 ≈ **19 GB of heap**.

Why not one giant executor? Long garbage-collection pauses. Why not 15 tiny ones? Each gets little memory, broadcast tables are copied 15 times, and tasks cannot share spare memory.

## Sizing from the data
📖 Learning Spark: [p. 177–183](/books/learning_spark#page=201)

1. Find the biggest **shuffle** in the Spark UI (Stages tab, *Shuffle Read*).
2. Aim for roughly **128 to 200 MB per shuffle partition**. 500 GB ÷ 200 MB ≈ **2,500 partitions** (`spark.sql.shuffle.partitions`, default 200). With AQE on, start high and let it merge small ones.
3. Count the rounds: 2,500 partitions on 64 cores ≈ 39 rounds. At 30 seconds a task, that stage takes about 20 minutes.
4. Too slow? Add cores. Spilling? Make partitions smaller, or give each core more memory.

Then **measure and adjust**. The first guess is only a starting point.

## On Databricks
- **Serverless** is what Databricks recommends for most new work. There is nothing to size.
- On classic compute there is **one executor per worker node**, so choosing the node *is* choosing the executor. Leave executor memory settings alone.
- Same total, different shape: 2 workers of 16 cores and 128 GB equal 8 workers of 4 cores and 32 GB.

| Job | Lean towards |
|---|---|
| Simple batch (read, filter, write) | cheaper nodes with less memory and storage |
| Heavy joins and aggregations | fewer, bigger workers, so less data crosses the network |
| Spill or out-of-memory errors | more memory per core |
| The same tables read again and again | nodes with local disks, for disk caching |
| Quiet and busy periods | autoscaling (it scales down poorly for streaming) |
| Not urgent, cost matters | spot instances |

Check the current [Databricks compute guidance](https://docs.databricks.com/aws/en/compute/cluster-config-best-practices) before choosing: instance types and features change often.

## What more hardware does not fix
- **Skew:** one huge partition is one task on one core (lesson 6).
- **Too few partitions:** 4 partitions use 4 cores, even if you have 400.
- **Reading data you do not need:** filter and select fewer columns first.

## What the book covers
📖 In the book: [p. 285–287](/books/spark_definitive_guide#page=285), [p. 319–320](/books/spark_definitive_guide#page=319)

The book gives no sizing recipe: everything above it goes further than the book. It does argue for elastic clusters (separate storage from compute, one cluster per workload) and lists the levers for sharing a fixed one: static limits, dynamic allocation and fair scheduling.

## Questions
Write your answers before opening the model answers.

1. A node has 32 cores and 128 GB. You manage Spark yourself. How many executors, and how much heap each?
2. A stage shuffles 1 TB. About how many partitions? How many rounds on 10 workers with 16 cores each?
3. One task takes 40 minutes and the rest take 1. Will more nodes help?
4. Every task is slow and spills heavily. What do you try first, then second?

<details><summary>Model answers (after you wrote yours)</summary>

1. Leave 1 core and about 2 GB: 31 cores, 126 GB. About 5 cores each gives 6 executors. 126 ÷ 6 = 21 GB, so about 19 GB of heap.
2. 1,000,000 MB ÷ 200 MB ≈ 5,000 partitions. 160 cores, so about 32 rounds.
3. No. That is skew: the slow task still runs on one core. Fix how the data is split.
4. First more shuffle partitions, so each task holds less. Then more memory per core: bigger or memory-heavier nodes, or fewer cores per executor.

</details>
