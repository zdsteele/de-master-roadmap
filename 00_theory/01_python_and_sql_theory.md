# 01 — Python & SQL theory for data engineering interviews
Practice: `01_dsa/`, `02_sql/`. Read this, then answer the questions out loud without notes.

## Python you must own
* **Data model:** everything is an object; names are references. Mutable (list, dict, set) vs immutable (int, str, tuple). Default-argument trap (`def f(x=[])`). Shallow vs deep copy (`copy.deepcopy` — the test harness uses it).
* **Complexity of built-ins:** list append O(1) amortised, `list.pop(0)`/`insert(0)` O(n), `x in list` O(n), `x in set/dict` O(1) avg, `sorted` O(n log n) (Timsort, stable), `heapq` push/pop O(log n), `deque` both ends O(1).
* **Iterators/generators:** lazy, constant memory — the way to process files bigger than RAM; `yield`, generator expressions, `itertools`.
* **Comprehensions, `collections` (Counter, defaultdict, deque, OrderedDict), `functools` (cache, partial, reduce), dataclasses, typing.**
* **Concurrency:** GIL → threads help I/O-bound, processes help CPU-bound; `asyncio` for many network calls. Spark/Dask sidestep this.
* **Files & data:** `csv`/`json`/`pathlib`, Parquet via `pyarrow`, pandas pitfalls (copy vs view, dtype object, memory ×5–10 of file size), chunked reads.
* **Testing & hygiene:** pytest, fixtures, mocking I/O, idempotent functions, logging not `print`, config via env vars, no secrets in code.

## SQL you must own (do all 20 in `02_sql/`)
* **Logical order:** FROM/JOIN → WHERE → GROUP BY → HAVING → window functions → SELECT → DISTINCT → ORDER BY → LIMIT. (Why you can't use a window function in WHERE.)
* **Joins:** inner/left/right/full/cross/semi/anti; join-row-multiplication; `NOT IN` + NULL trap (use `NOT EXISTS`); join on non-equality (interval joins — Q17).
* **NULL logic:** three-valued; `NULL = NULL` is NULL; `COUNT(*)` vs `COUNT(col)`; aggregates skip NULL; `COALESCE`. (Q18 is the bug class that bit you in production.)
* **Windows:** `ROW_NUMBER/RANK/DENSE_RANK`, `LAG/LEAD`, running totals with frames (`ROWS` vs `RANGE`; default frame with ORDER BY is RANGE UNBOUNDED PRECEDING..CURRENT ROW → ties share a running total!), `NTILE`, percent of total (`SUM() OVER ()`).
* **Patterns:** top-N per group, dedup (`ROW_NUMBER` = 1), gaps & islands (Q11), sessionization (Q13), SCD2 as-of join (Q20), median (Q15), pivot via conditional aggregation (Q14), recursive CTE (Q19), retention cohorts (Q12).
* **Performance:** index/partition/cluster pruning, sargable predicates (`WHERE date >= ...` not `WHERE func(date)`), avoiding SELECT *, join order/broadcast, reading the EXPLAIN plan.

## Explain-it-out-loud questions
1. Why does `HAVING COUNT(*) = COUNT(col)` drop a whole group when one row is NULL? (SQL Q18 / lakehouse ex04)
2. `RANK` vs `DENSE_RANK` vs `ROW_NUMBER` on salaries 9,7,7,5 — what does each return for the 7s and 5?
3. When does `LEFT JOIN ... WHERE right.col = x` silently become an inner join? (and how do you fix it)
4. Strict vs inclusive interval overlap — which rows differ for a zero-length interval? (ex06)
5. Dict lookup is O(1) *average* — what degrades it, and what does Python do about it?
6. Generator vs list for a 50 GB file — memory, laziness, reusability.
