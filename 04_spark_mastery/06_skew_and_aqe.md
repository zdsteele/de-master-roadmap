# 06 — Skew and Adaptive Query Execution

## Skew
If one key holds most rows, its partition is huge and one task runs long after the rest finish. In the UI, the stage's **max** task time or shuffle read is far above the **median**.

## AQE
📖 Learning Spark: [p. 345–348](/books/learning_spark#page=369)

Adaptive Query Execution (on by default) re-optimizes using real statistics from finished shuffle stages. It can:
- merge small shuffle partitions,
- switch a sort-merge join to a broadcast join,
- split skewed partitions in joins.

A partition is treated as skewed when it is over 5 times the median **and** over 256 MB (both configurable). The lab lowers the sizes so the tiny data qualifies.

## Fixes, roughly in order
📖 Learning Spark: [p. 343–345](/books/learning_spark#page=367)

1. Filter out junk keys (`NULL`, `0`, `unknown`).
2. Broadcast the other side.
3. Let AQE split the partition.
4. **Salt:** add a sub-key to the large side and replicate the small side once per salt value.

## Skew in the book
📖 In the book: [p. 309–312](/books/spark_definitive_guide#page=309)

The book's symptoms: a stage finishes except for a handful of tasks, the same ones every run, and adding machines does not help. Its remedies: more partitions, partition by another combination of columns, filter out NULL keys first, more executor memory, check for one unhealthy machine, replace UDFs, and speculation for a slow node (not for skew itself). It predates Adaptive Query Execution, which is why it has no automatic fix.

## Lab
`./run.ps1 06`. One partition holds about 2.7 of 3 million rows. Salting spreads it out, though not perfectly, because 8 salts hashed into 8 partitions collide. The AQE plan shows `SortMergeJoin(skew=true)` and keeps the initial plan below for comparison.

## Questions
1. Why does adding more shuffle partitions not fix a single hot key?
2. What does salting cost?
3. Why can AQE not plan these changes before the job runs?
