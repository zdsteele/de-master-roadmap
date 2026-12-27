# Databricks practice quiz — 30 questions (answers are in answers.md; try first)
Write your answer on paper/notes before checking. Several questions come from real failure modes in this repo's labs.

**Platform**
1. Which cluster type should a nightly production job normally run on, and why not an all-purpose cluster?
2. What does Photon accelerate, and what kind of workload benefits least?
3. What is the difference between a view and a temporary view in Databricks SQL (scope and lifetime)?

**Delta Lake**
4. A bad `UPDATE` ran an hour ago. Give two ways to see the table as it was before and one way to put it back.
5. What does `VACUUM` do, what is the default retention, and why can lowering it break a running stream or a time-travel query?
6. `OPTIMIZE` vs `OPTIMIZE ... ZORDER BY (col)` — what does each do? When does Z-order help data skipping and when does it not?
7. What are deletion vectors and what problem do they reduce?
8. Name three things recorded in a Delta transaction-log commit file and how readers find the latest version quickly.
9. You append a column in the source data and the write fails. What option lets the write evolve the schema, and what does Delta enforce by default?
10. What is Change Data Feed and what extra columns does reading it return?

**ELT / Spark SQL & Python**
11. Write the shape of a `MERGE INTO` that upserts and deletes rows flagged `op = 'D'`.
12. `COPY INTO` vs Auto Loader: what is the key difference in how they track already-loaded files, and when would you still pick `COPY INTO`?
13. In Spark 4 (ANSI mode on) `CAST('x' AS INT)` — what happens, and what is the tolerant alternative?
14. A `NOT IN (subquery)` returns zero rows although you expect results. Likely cause and fix?
15. Which functions turn an array column into one row per element, and which keeps rows whose array is empty or NULL?

**Streaming & Auto Loader**
16. What identifies "how far a stream has read" and where is it stored? What happens if you change the checkpoint location?
17. What does `trigger(availableNow=True)` do compared with a continuously running micro-batch stream?
18. A stream reads a Delta table and someone runs `UPDATE` on the source. What error appears and what are the two escape hatches (and the cost of each)?
19. State what a watermark does and what happens to events that arrive later than it allows.
20. Auto Loader format name and one reason it scales better than listing a directory with Spark batch reads.
21. In Auto Loader, what is `cloudFiles.schemaLocation` for, and what is the rescued data column?

**Declarative pipelines (DLT / Lakeflow)**
22. Streaming table vs materialized view — which is incremental over append-only sources and which recomputes (or incrementally maintains) a query result?
23. A pipeline expectation can warn, drop, or fail. Which action keeps bad rows, which removes them, and which stops the update?
24. What exactly does a **full refresh** do to a streaming table, and why can it be dangerous if the source retention is short?

**Jobs / production**
25. Task B depends on task A in a Workflow; A succeeded, B failed. What does "repair run" do?
26. Where should secrets live, and how does a notebook read one without printing it?
27. Why use Databricks Asset Bundles (or similar) instead of editing jobs by hand in the UI?

**Unity Catalog**
28. Give the three-level namespace and one object that lives under a schema besides tables.
29. Managed vs external table: what happens to the data files on `DROP TABLE` in each case?
30. Which privilege lets a user read a table, and which additional privileges are needed on the parent objects to reach it?
