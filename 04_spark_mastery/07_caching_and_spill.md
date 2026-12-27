# 07 — Caching and spill

## Caching
Without caching, each action recomputes the lineage (shuffle files already written may be reused). `persist()` keeps the result; it is lazy and fills on the first action.

- Cache when a costly result is reused several times.
- Do not cache what is used once or is cheap to reread.
- `unpersist()` when finished.
- The DataFrame default level is memory, then disk.

A **checkpoint** writes data out and cuts the lineage, which helps long iterative jobs.

## Spill
When a sort, join or aggregation cannot fit in its execution memory, it writes temporary data to local disk and merges it later. The job succeeds but slows down. The Stages tab shows *Spill (Memory)* and *Spill (Disk)*.

Fixes: more shuffle partitions, fewer columns, filter earlier, handle skew, then more memory per core.

## Lab
`./run.ps1 07 -Hold 300`. The second run without cache may already be faster (warm-up and file-system caching), so compare with care. `InMemoryTableScan` in the plan proves the cache is used. Check the Stages tab for spill; data this size may not trigger it. If not, raise the row count, or see the guaranteed spill lab `ex07` in the lakehouse folder.

## Questions
1. Why can caching make a job slower?
2. Why does more memory per **core** matter more than total executor memory?
3. When is writing a table better than `persist()`?
