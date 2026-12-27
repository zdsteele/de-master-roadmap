# 04 — Catalyst, Tungsten and reading plans

## Catalyst, the optimizer
1. **Parsed** logical plan: what you wrote.
2. **Analyzed:** column and table names resolved against the catalog.
3. **Optimized:** rules applied, such as predicate pushdown, column pruning and constant folding.
4. **Physical:** concrete operators and strategies chosen.

SQL and the DataFrame API produce the same plans.

## Tungsten, the execution engine
Rows are kept in a compact binary format rather than as Java objects, which saves memory and GC work. **Whole-stage code generation** fuses operators into one compiled function; `*(n)` in a plan marks a generated stage.

## Reading a physical plan
Read from the bottom (sources) up.

| You see | Meaning |
|---|---|
| `Exchange` | shuffle |
| `BroadcastExchange` | one side copied to every executor |
| `HashAggregate` with `partial_` | pre-aggregation before the shuffle |
| `PartitionFilters` | whole directories skipped |
| `PushedFilters` | filters given to the Parquet reader, which can skip row groups |
| `ReadSchema` | the columns actually read |

## Lab
`./run.ps1 04`. You asked for `payload` but never used it in the output, so it is missing from `ReadSchema`. `region` appears under `PartitionFilters`; `amount` under `PushedFilters`.

## Questions
1. Why can a Python UDF in a filter prevent pushdown?
2. What is the difference between a partition filter and a pushed filter?
3. Why does `select` early matter less with Parquet than with CSV?
