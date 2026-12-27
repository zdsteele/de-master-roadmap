# 05 PySpark practice (34 problems)

Interview-style PySpark: DataFrame API, joins, windows, complex types, and plan-reading. Each problem is a stub in the `.py` file whose docstring IS the full statement, (raises `NotImplementedError` = TODO) and tests that run on **real Spark 4.0.1 inside Docker**.

## Run
```powershell
cd ..\05_lakehouse\stage1_cluster ; docker compose up -d      # once per session
cd ..\..\03_pyspark
./run.ps1 01_dataframe_basics.py                 # whole file (local[2] inside the driver container - fast start)
./run.ps1 03_windows.py sessionize               # one problem (by name filter) - this is what counts as a deliberate REVIEW
./run.ps1 03_windows.py -Cluster                 # same, but submit to the 3-worker cluster
```
(bash: `./run.sh 03_windows.py sessionize`, `CLUSTER=1 ./run.sh ...`.) First run of a session takes ~15 s (JVM + session start).
The folder is mounted into the containers as `/opt/pyspark_practice`; edit files on your host as usual.

## What the tests do
* Build the input DataFrames, call your function, and compare **column names + rows** (row order ignored, floats rounded to 4 dp).
* Plan/behaviour problems (`05_performance_and_plans`, `join_with_broadcast`) check partition counts and the physical plan.
* A failing query prints the first useful lines, not Spark's 200-line stack trace (Spark logging is switched off in the harness).
* **Spark 4 runs with ANSI mode ON**: bad casts and missing map keys raise errors. Several problems are built around that on purpose.

## How these tests were verified
All 34 pass against reference solutions I wrote and then deleted (so there's no answer key in the repo), and 10 deliberately-wrong
solutions (NULL-dropping filter, NOT IN with NULL, the null-poisoned dedup, strict-inequality interval join, inner explode,
`>=` instead of `>` in sessionize, forgetting distinct, repartition instead of coalesce, a Python UDF, a plain cast) were each rejected.
Still, if a correct-looking answer fails, read the statement again, then ask me.

## Sets
| File | Problems | Focus |
|---|---|---|
| 01_dataframe_basics | 6 | select/filter/when, strings, dates, NULL handling |
| 02_aggregations_joins | 7 | groupBy, anti/semi/left joins, self join, pivot, broadcast |
| 03_windows | 11 | ranking, lag, dedup, streaks, sessionization, SCD2, zero-order hold |
| 04_complex_types | 5 | explode, collect_set, from_json, structs, maps |
| 05_performance_and_plans | 5 | partitions, pushdown, UDF-free plans, approximate counts |
