# 10 — Structured Streaming

A stream is treated as a table that keeps growing. By default Spark processes it as a series of **micro-batches** using the same engine as batch.

| Concept | Meaning |
|---|---|
| **Trigger** | how often a batch starts |
| **Checkpoint** | saved offsets, commits and state, used to resume |
| **State** | what must be remembered between batches (windows, joins, dedup) |
| **Watermark** | how late data may arrive; lets Spark finalize windows and drop old state |
| **Output mode** | append (final rows), update (changed rows), complete (whole result) |

End-to-end **exactly-once** needs a replayable source, the checkpoint, and an idempotent or transactional sink (Delta is one).

## Lab
`./run.ps1 10`. In append mode only windows older than the watermark are emitted, so the newest window is missing from the output. The first window is partial.

Then do `ex02` and `ex03` in the lakehouse folder for checkpoint and late-data failures.

## Questions
1. What grows without bound if a stateful query has no watermark?
2. What happens if you delete the checkpoint and restart?
3. Why is the latest window not in the output yet?
