# IoT sensors with late data
10,000 machines send a temperature reading every 10 seconds. Devices lose connectivity and can deliver data up to 2 days late, sometimes twice. Engineers want hourly averages per machine and per site.

Define each medallion layer: grain, keys, partitioning, and how late data is handled.

## Model answer
| Layer | Grain | Notes |
|---|---|---|
| Bronze | one row per received message | append only, includes `ingested_at`; duplicates kept |
| Silver | one row per `(machine_id, event_ts)` | deduplicated with MERGE; partitioned by event date |
| Gold | one row per `(machine_id, event_hour)` | `count`, `sum`, `min`, `max` |

- Volume: 10,000 × 8,640 readings = **86.4 million rows a day**. Partition by date and cluster by `machine_id`; partitioning by machine would create tiny files.
- Store `sum` and `count`, not the average, so site averages can be computed correctly. An average of averages is wrong when counts differ.
- Late data: recompute the affected `(machine, hour)` groups and MERGE. A streaming watermark shorter than 2 days would silently drop readings.
- A `dim_machine` with type 2 site assignment attributes each reading to the site the machine was at **then**.
