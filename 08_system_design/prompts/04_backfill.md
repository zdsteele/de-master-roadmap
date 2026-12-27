# Backfill after a bug
A transformation has been computing tax wrongly for 90 days. Downstream dashboards and a finance export depend on it. Fix it.

## Model answer
1. **Scope:** which tables, dates and consumers? Freeze or warn the finance export.
2. Fix the code with a test that reproduces the bug.
3. Rebuild from bronze into a **shadow table**, in date chunks.
4. Compare old and new: row counts, totals, a sample by hand.
5. Swap atomically (overwrite the range with `replaceWhere`), keeping the old table version to roll back.
6. Rebuild downstream in dependency order; agree with finance how to restate closed periods.
7. Write a short postmortem and add a data-quality check that would have caught it.

- Keep the live pipeline writing: backfill a bounded past range, or pause it briefly and say so.
- A streaming checkpoint reset alone re-reads the source and can **duplicate** data (lakehouse `ex05`).
