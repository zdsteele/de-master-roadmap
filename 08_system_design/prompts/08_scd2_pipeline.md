# Keep customer history
The CRM sends a full snapshot of 5 million customers every night. Analysts need to know what a customer looked like on any past date.

## Model answer
- Land each snapshot in bronze with its `snapshot_date`.
- Compare with current silver rows using a hash of tracked columns.
- Changed: close the current row (`valid_to = snapshot_date`) and insert a new one. New: insert. Missing from the snapshot: close it, after confirming the file is complete.
- Do both steps in one MERGE (stage changed rows twice: once to close, once to insert).
- Intervals are half-open `[valid_from, valid_to)`; one current row per customer, tested after each load.
- Guard: refuse to apply a snapshot with far fewer rows than the last one, or a partial file would close millions of customers.
- Re-running a date must change nothing; loading dates out of order needs a rebuild from bronze.
