# 02 — The JVM and Spark memory

You do not need to write Java to understand this.

## The JVM in five ideas
1. **Bytecode:** Scala and Java compile to bytecode, which the JVM runs.
2. **JIT compilation:** frequently run code is compiled to machine code while running, so first runs are slower.
3. **Heap:** where objects live. `-Xmx` sets the maximum (`spark.driver.memory`, `spark.executor.memory`).
4. **Garbage collection (GC):** unreachable objects are reclaimed. Spark uses the JVM's collector (G1 here). "Young" collections are cheap; frequent "old" or full collections signal memory pressure.
5. **Off-heap:** memory outside the heap (network buffers, native libraries, Python workers).

## How Spark divides the heap
📖 Learning Spark: [p. 177–180](/books/learning_spark#page=201)

```
heap
├── 300 MB reserved
└── the rest
    ├── 60%  unified memory (spark.memory.fraction)
    │        execution: shuffle, sort, join, aggregation
    │        storage:   cache and broadcast
    └── 40%  user memory: your objects and Spark's bookkeeping
```
Execution and storage borrow from each other. Execution can evict cached blocks down to the protected share (`spark.memory.storageFraction`, 0.5); storage cannot evict execution.

## Outside the heap
`spark.executor.memoryOverhead` (default 10% of executor memory, at least 384 MB) sizes the extra room in **YARN and Kubernetes** containers. Exceed the container limit and the process is killed, with no Java stack trace. Standalone mode, as in this lab, does not enforce it.

## Two different "out of memory" failures
| Symptom | Likely cause |
|---|---|
| `java.lang.OutOfMemoryError` on the **driver** | `collect()`, `toPandas()`, or a huge broadcast |
| Same on an **executor** | oversized partitions, skew, large rows, exploding joins |
| Container killed by the cluster manager | off-heap or Python memory beyond the overhead |

## Memory pressure and garbage collection, from the book
📖 Learning Spark: [p. 167–170](/books/learning_spark#page=191)

📖 In the book: [p. 323–325](/books/spark_definitive_guide#page=323)

When memory is tight, the JVM spends its time collecting garbage. The heap has a **young** generation (Eden plus two survivor spaces) for short-lived objects and an **old** generation for long-lived ones such as cached data. A minor collection cleans the young one; a **full** collection traces everything and is slow.

To investigate, add `-verbose:gc -XX:+PrintGCDetails` (on current Java, `-Xlog:gc*`) to `spark.executor.extraJavaOptions` and read the worker logs, or look at GC time in the UI. DataFrame code creates few objects, which is the best fix there is.

## Lab
`./run.ps1 02`. Compare heap used before and after caching, the cached size, and the GC counts. Heap figures include garbage not yet collected, so the jump is larger than the cached size.

## Questions
1. With a 4 GB executor heap, about how much is unified memory?
2. Why can raising executor memory make GC pauses longer?
3. Why is `collect()` on a large DataFrame dangerous even with large executors?
