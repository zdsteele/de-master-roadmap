# Stage 5 — Declarative pipelines (Spark Declarative Pipelines, `pyspark.pipelines`)

> **STATUS: written, NOT executed.** Everything in stages 1, 2, 3, 4, 7 was run on this machine. This stage needs Spark **4.1+**
> and a Delta release built for it, which differs from the Spark 4.0.1 / Delta 4.0.1 pair the rest of the lab uses. API and CLI
> flags below are from memory of the 4.1 docs — verify against https://spark.apache.org/docs/latest/declarative-pipelines-programming-guide.html
> before trusting any flag.

## Compatibility facts found (Dec 2026)
* Delta 4.1+ ships Spark-suffixed artifacts: `delta-spark_4.1_2.13` etc.; Delta 4.5.0 supports Spark 4.1–4.3 (and dropped 4.0).
  Delta 4.0.x is the last line for Spark 4.0. → You cannot just bump Spark in `spark_cluster/.env`; bump **both** SPARK_VERSION and
  DELTA_VERSION and change the jar names in the Dockerfile (`delta-spark_4.1_2.13-<ver>.jar`). Check https://github.com/delta-io/delta/releases.
* Decision rule from your brief: **if a real incompatibility shows up, fall back to the hand-rolled version** — that already exists and
  is verified: `../../../spark_cluster/work/ex05_full_refresh.py` (checkpoint delete + truncate = full refresh).

## Suggested way to do it
1. Copy `spark_cluster` to a sibling folder `stage5_cluster`, set `SPARK_VERSION=4.1.x` / matching `DELTA_VERSION` in `.env`, fix Dockerfile jar names, `docker compose up -d --build`.
2. Put `pipeline/` (this folder) in the mounted `work/` dir and run inside the master container:
   ```
   cd /opt/work/pipeline
   spark-pipelines run                       # incremental refresh: streaming tables resume from their checkpoints
   spark-pipelines run --full-refresh-all    # reset ALL checkpoints + truncate -> reprocess all history
   spark-pipelines run --full-refresh bronze_events    # one table only
   ```
3. Time both and compare rows read, exactly as in ex05. Read the Spark UI / event log for "numInputRows".
4. Write down: what does the *framework* do for you that ex05 made you do by hand? (dependency graph, checkpoint location management,
   truncate+reset as one operation, retries, expectations/data-quality, protection flags.)

Files: `pipeline/spark-pipeline.yml`, `pipeline/transformations/medallion.py`.
