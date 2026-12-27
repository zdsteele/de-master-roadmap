# Late and out-of-order events
Mobile apps send events that can be days late. Daily active user numbers are published each morning. What do you do when yesterday's number changes?

## Model answer
- Separate **event time** from **ingestion time** and keep both.
- Measure the lateness distribution before choosing a cut-off.
- Streaming state uses a watermark for the common case; a daily batch **restates** the last N days from bronze for the long tail.
- Overwrite whole affected date partitions, or MERGE by `(date, user_id)`, so restating twice gives the same result.
- Tell consumers the contract: figures are provisional for N days, then final. Store `as_of` if they need to reproduce what was published.

**The mistake to avoid:** a watermark silently dropping data nobody counts. Count and alert on rows later than the threshold.
