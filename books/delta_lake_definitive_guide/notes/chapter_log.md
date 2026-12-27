# Chapter log — Delta Lake: The Definitive Guide
One row per chapter. "Differences" = anything where the book's text/code and the image (Spark 4.0.1 / Delta 4.0.1 / deltalake 1.4.0) disagree.
Also add real findings to `profiles/<you>/notes/learning_log.md`.

| Ch | Title | Status | Lab link | Differences / surprises |
|---|---|---|---|---|
| 1 | | Todo | | |
| 2 | Installing Delta Lake | In progress | lakehouse ex01 | pandas missing from the image (added); see entry below |
| 3 | Essential Delta Lake operations (CRUD) | Todo | ex01 (UPDATE/DELETE/MERGE), SQL Q4 | |
| … | | | | |

## Entries
### 2026-12-15 — Ch 2 setup
- Book's Python snippet (`write_deltalake` / `DeltaTable(...).to_pandas()`) ran **unchanged** on deltalake 1.4.0 once pandas was installed.
- **Difference:** the image has no pandas (`ModuleNotFoundError: pandas`). Fixed with a one-line derived Dockerfile.
- **Difference:** the book's printed output shows rows 0..10 in order; reading the table back returned the *second* file's rows first (6..10, then 0..4).
  Row order across files is not guaranteed in a Delta read — don't rely on it; add an `ORDER BY`/sort.
- The book targets older Delta/delta-rs; `deltalake.writer.write_deltalake` still importable in 1.x, but check imports in later chapters (`from deltalake import write_deltalake` is the current form).
- To explore: open `work/tables/spark_check/_delta_log/00000000000000000000.json` and `...01.json` in your editor — compare with the lab's ex01 output.
