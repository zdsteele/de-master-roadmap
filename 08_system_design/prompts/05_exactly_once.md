# Payments without duplicates
Payment events arrive through Kafka. A producer can retry, and your job can crash mid-write. Totals must be exactly right.

## Model answer
Be precise: delivery is at-least-once; you make the **effect** happen once.

- Producer: idempotent producer, and a stable business `payment_id` created at the source.
- Consumer: Structured Streaming checkpoint plus a transactional sink (Delta).
- Deduplicate by `payment_id` with an insert-only MERGE inside `foreachBatch`, so a replayed batch adds nothing.
- Never use a random ID generated in the pipeline as the key: a retry produces a new one.
- NULL keys do not match in SQL: reject them to a dead-letter table (lakehouse `ex04`).
- Reconcile daily against the payment provider's statement. This catches what design misses.
