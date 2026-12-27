# Data modeling and warehousing
## Core ideas
* **OLTP vs OLAP:** row-store/normalised/transactions vs column-store/denormalised/scans. Columnar formats (Parquet) give column pruning + compression + predicate pushdown via row-group stats.
* **Dimensional modeling (Kimball):** *fact* tables (events/measures at a declared **grain**) + *dimension* tables (who/what/where/when). Star vs snowflake. Surrogate keys vs natural keys. Conformed dimensions. Date dimension.
  Fact types: transaction, periodic snapshot, accumulating snapshot, factless.
* **SCD (slowly changing dimensions):** Type 1 overwrite · Type 2 new row with `valid_from/valid_to/is_current` (SQL Q20 as-of join) · Type 3 previous-value column. Half-open `[from, to)` intervals avoid double matches on the boundary.
* **Normal forms** (1NF–3NF) and why analytics denormalises; **Data Vault** (hubs/links/satellites) as the alternative for auditability.
* **Medallion:** bronze (raw, replayable) → silver (clean, conformed, deduped) → gold (business aggregates). Each layer independently rebuildable (lakehouse ex08).
* **Batch vs incremental loading:** full reload, incremental by watermark column, CDC (log-based), MERGE upsert; late-arriving data; **idempotency** (re-run = same result).
* **ELT vs ETL**; dbt-style SQL transformations, tests (unique, not_null, relationships, accepted_values), documentation, lineage.
* **Data quality dimensions:** completeness, uniqueness, validity, timeliness, consistency — turn each into a query (see the verification query in ex04).
* **Partitioning vs clustering:** partition by low-cardinality, query-filtered column (date); avoid millions of tiny partitions; cluster/Z-order for high-cardinality filters (ex07).

## How to practise
Open http://127.0.0.1:5055/build. For each exercise, write your answer (tables, grain, keys, sample SQL) **before** opening the model answer.

## A method that works for any model
1. **Business process:** what event are we measuring?
2. **Grain:** finish the sentence "one row per ...". Do this before naming any column.
3. **Dimensions:** who, what, where, when, how.
4. **Facts:** numeric measures, each marked additive, semi-additive or non-additive.
5. **History:** for each changing attribute, overwrite (type 1) or keep versions (type 2)?
6. **Loading:** key, late data, re-runs, deletes.

## Self-check questions
- Why is a surrogate key needed for SCD2?
- What breaks if a fact table mixes grains?
- How do you backfill a type 2 dimension?
- Why are deletes hard in append-only lakes, and how do MERGE and Change Data Feed help?
