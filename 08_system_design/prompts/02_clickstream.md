# Clickstream analytics
A website produces 50,000 events per second at peak. Product wants a dashboard no more than 5 minutes behind, and two years of history for analysis.

## Model answer
**Numbers:** at 1 KB per event, peak is about 50 MB/s; if the daily average is a third of peak, about 1.4 TB a day before compression.

**Design:** collector API → Kafka (keyed by session or user) → Structured Streaming → bronze → silver (parsed, deduplicated on `event_id`) → gold 1-minute and hourly aggregates → dashboard.

- Validate the schema at ingestion; send bad records to a dead-letter table rather than failing the stream.
- Partition by event date, not by hour and user. Compact small files.
- Deduplicate with `event_id` inside a watermark, because clients retry.
- Retain raw data with a lifecycle policy; remove or hash personal data in silver.

**Trade-off:** a 5-minute target allows triggered micro-batches, far cheaper than continuous processing.
