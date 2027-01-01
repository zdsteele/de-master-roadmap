# 05 — Join strategies

| Strategy | How it works | Good when | Watch out for |
|---|---|---|---|
| **Broadcast hash** | small side copied to every executor and hashed | one side is small | memory on driver and executors |
| **Sort-merge** | shuffle both sides by key, sort, merge | both large (usual default) | shuffle cost, skew |
| **Shuffle hash** | shuffle both, hash the smaller per partition | one side clearly smaller | hash table must fit |
| **Broadcast nested loop / Cartesian** | compare many pairs | non-equi conditions | cost grows with rows × rows |

`spark.sql.autoBroadcastJoinThreshold` (10 MB) controls automatic broadcasting and relies on size **estimates**, which can be badly wrong after filters or on tables without statistics. `F.broadcast(df)` is a hint that overrides the estimate.

Not every side can be broadcast: in a left outer join, only the right side can.

## Also check the logic
📖 Course slides: [Spark SQL, p. 64–68](/books/slides_spark_sql#page=64)
- Duplicate keys on both sides multiply rows.
- `NULL` never equals `NULL`; use `eqNullSafe` if you need that.

## The join types, from the book
📖 Learning Spark: [p. 148–149](/books/learning_spark#page=172)

📖 In the book: [p. 145–152](/books/spark_definitive_guide#page=145)

A join has an **expression** (do these two rows match?) and a **type** (what to keep).

```python
on = person["graduate_program"] == graduateProgram["id"]
person.join(graduateProgram, on, "inner")     # also: outer, left_outer, right_outer, left_semi, left_anti, cross
```
| Type | Keeps |
|---|---|
| inner (default) | matching pairs |
| full outer / left / right | everything from both / the left / the right, NULLs where unmatched |
| left_semi | left rows that have a match: a **filter**, no right columns, no duplication |
| left_anti | left rows with **no** match |
| cross | every left row with every right row: 1,000 × 1,000 = 1,000,000 |

`NATURAL JOIN` matches on equal column names by itself, which can silently join unrelated `id` columns. Avoid it.

Anti join and `NOT IN` differ with NULLs: one NULL in a `NOT IN` list returns no rows at all. `left_anti` (like `NOT EXISTS`) does not do that.

## Any boolean expression, and duplicate names
📖 In the book: [p. 153–155](/books/spark_definitive_guide#page=153)

```python
person.withColumnRenamed("id", "personId").join(sparkStatus, expr("array_contains(spark_status, id)"))
```
A condition that is not an equality cannot use hash or sort-merge, so it gets a nested loop: expensive.

`Reference 'x' is ambiguous` means both sides kept a column of that name. Three fixes: join on the **name** (`join(other, "graduate_program")`, keeps one column), `drop(other["col"])` afterwards, or rename before joining.

## How the book describes execution
📖 Learning Spark: [p. 187–197](/books/learning_spark#page=211)

📖 In the book: [p. 156–159](/books/spark_definitive_guide#page=156)

- **Big to big: shuffle join.** Every node exchanges data so equal keys meet. Expensive in network traffic.
- **Big to small: broadcast join.** The small table is copied to every executor once, then no more communication; CPU becomes the limit.
- `broadcast(df)` or `/*+ BROADCAST(t) */` is a hint, not an order. Broadcasting something big can crash the driver, which has to collect it first.
- If both sides are already partitioned by the key, Spark can skip the shuffle.

**Since the book:** you can also hint `MERGE`, `SHUFFLE_HASH` and `SHUFFLE_REPLICATE_NL`, Adaptive Query Execution can switch to a broadcast at run time, and cross joins are allowed by default since Spark 3.0.

## Lab
`./run.ps1 05`. The same join appears as `BroadcastHashJoin`, then `SortMergeJoin` with two `Exchange` nodes. The non-equi join becomes a `CartesianProduct`. To speed up range joins, add an equality condition (for example a time bucket) so Spark can partition the work.

## Questions
1. Why does broadcasting remove the shuffle of the large side?
2. A "small" table is 8 MB on disk but causes OOM when broadcast. Why?
3. How would you find a join that is multiplying rows?
