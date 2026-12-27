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
- Duplicate keys on both sides multiply rows.
- `NULL` never equals `NULL`; use `eqNullSafe` if you need that.

## Lab
`./run.ps1 05`. The same join appears as `BroadcastHashJoin`, then `SortMergeJoin` with two `Exchange` nodes. The non-equi join becomes a `CartesianProduct`. To speed up range joins, add an equality condition (for example a time bucket) so Spark can partition the work.

## Questions
1. Why does broadcasting remove the shuffle of the large side?
2. A "small" table is 8 MB on disk but causes OOM when broadcast. Why?
3. How would you find a join that is multiplying rows?
