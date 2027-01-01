# 04 — Catalyst, Tungsten and reading plans

## Catalyst, the optimizer
📖 Learning Spark: [p. 76–82](/books/learning_spark#page=100)

📖 Course slides: [Spark SQL, p. 14–21](/books/slides_spark_sql#page=14)
1. **Parsed** logical plan: what you wrote.
2. **Analyzed:** column and table names resolved against the catalog.
3. **Optimized:** rules applied, such as predicate pushdown, column pruning and constant folding.
4. **Physical:** concrete operators and strategies chosen.

SQL and the DataFrame API produce the same plans.

## Tungsten, the execution engine
Rows are kept in a compact binary format rather than as Java objects, which saves memory and GC work. **Whole-stage code generation** fuses operators into one compiled function; `*(n)` in a plan marks a generated stage.

## Reading a physical plan
📖 Learning Spark: [p. 358–360](/books/learning_spark#page=382)

Read from the bottom (sources) up.

| You see | Meaning |
|---|---|
| `Exchange` | shuffle |
| `BroadcastExchange` | one side copied to every executor |
| `HashAggregate` with `partial_` | pre-aggregation before the shuffle |
| `PartitionFilters` | whole directories skipped |
| `PushedFilters` | filters given to the Parquet reader, which can skip row groups |
| `ReadSchema` | the columns actually read |

## The book's version of the pipeline
📖 In the book: [p. 62–64](/books/spark_definitive_guide#page=62)

1. You write DataFrame, Dataset or SQL code.
2. Valid code becomes an **unresolved logical plan**: nothing has checked yet that the tables and columns exist.
3. The **analyzer** resolves names against the **catalog** (and fails here if one is missing).
4. The **Catalyst optimizer** rewrites the logical plan with rules, such as pushing filters and column selections toward the source.
5. **Physical planning** builds candidate plans and compares them with a cost model (for example, which join algorithm, based on table size).
6. The chosen plan runs as **RDD operations**, with Java bytecode generated at run time.

That is why Spark is often called a compiler: your query is compiled into RDD transformations. A missing column fails at step 3, immediately, even though no data has been read.

## Lab
`./run.ps1 04`. You asked for `payload` but never used it in the output, so it is missing from `ReadSchema`. `region` appears under `PartitionFilters`; `amount` under `PushedFilters`.

## Questions
1. Why can a Python UDF in a filter prevent pushdown?
2. What is the difference between a partition filter and a pushed filter?
3. Why does `select` early matter less with Parquet than with CSV?
