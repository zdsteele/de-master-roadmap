# Local lakehouse practice environment

**What you actually use:** [`../spark_cluster/`](../spark_cluster) (the Spark cluster behind the whole app). The Delta lessons explain with pictures; the scripts below are optional practice, and so are `stage2_minio/` and `stage3_unity_catalog/`. `extras/` holds optional stages that no lesson runs.

A real 3-worker Spark standalone cluster + Delta Lake, then layered: object storage → catalog → message bus → declarative pipelines → orchestration → serving.
Built and run on this machine (Windows 11, Docker 27.4). **Verified = I ran it and read the output.**

| Stage | What | Status | Entry point |
|---|---|---|---|
| 1 | Spark 4.0.1 master + 3 workers, Delta 4.0.1, local disk, Spark Connect (gRPC :15002) | ✅ verified | `../spark_cluster/` |
| 2 | MinIO (S3) + `s3a://` | ✅ verified (image swapped, see below) | `stage2_minio/` |
| 3 | Unity Catalog OSS v0.8.0, `unity.lake.events` | ✅ verified | `stage3_unity_catalog/` |
| 4 | Redpanda (Kafka API) → Delta bronze; plain-Python generator with late/dupe/out-of-order data | ✅ verified | `extras/stage4_streaming_sources/`, `../spark_cluster/work/datagen.py` |
| 5 | Spark Declarative Pipelines (needs Spark 4.1+) | ⚠️ written, not run | `extras/stage5_declarative_pipelines/` |
| 6 | Dagster + Airflow DAG | ⚠️ written, not run | `extras/stage6_orchestration/` |
| 7 | DuckDB `delta_scan()` over the Delta tables | ✅ verified (DuckDB 1.4.5) | `extras/stage7_serving/` |

## Quick start
```powershell
cd ../spark_cluster
docker compose up -d --build          # first build downloads ~1 GB
./submit.ps1 ex01_delta_basics.py     # (bash: ./submit.sh ex01_delta_basics.py)
```
Master UI http://localhost:8080 · driver UI http://localhost:4040 (while a job runs). Data lands in `../spark_cluster/data/` (git-ignore it).
Stack up for later stages (all overlays at once):
```powershell
docker compose -f docker-compose.yml -f ../05_lakehouse/stage2_minio/docker-compose.minio.yml `
               -f ../05_lakehouse/stage3_unity_catalog/docker-compose.uc.yml up -d --build
```
With the stage-2 overlay `spark-master` defaults to `LAKE_BASE=s3a://lakehouse`; pass `docker compose exec -e LAKE_BASE=/data ...` to force local disk.

## The four bug classes (each reproduced; before/after numbers printed)
| # | Script | You will see |
|---|---|---|
| 1 | `ex02_stream_checkpoint.py`, `ex03_watermark_late_data.py` | checkpoint layout (`offsets/`, `commits/`); `DELTA_SOURCE_TABLE_IGNORE_CHANGES` on UPDATE; `skipChangeCommits` hides the change silently (source −1.0 vs bronze 50.74); late event dropped by watermark (stream says 1, truth 2) |
| 2 | `ex04_dedup_null_bug.py` | buggy dedup wrongly loses **2,456** groups of 19,405; fixed loses 0; SQL verification query returns 0/0/0 |
| 3 | `ex05_full_refresh.py` | incremental reads 5,000 rows; checkpoint-reset-only reads 155,000 and **doubles the target to 310,000**; correct full refresh = truncate + reset |
| 4 | `ex06_zoh_interval_join.py` | strict `< >` loses the zero-duration stage sitting on a reading boundary; inclusive `<= >=` finds it |

Delta mechanics: `ex01` (log, versions, time travel, MERGE, OPTIMIZE 96→1 file, VACUUM safety), `ex07` (data skipping: random layout reads 16 files, clustered reads 1; Z-order; spill 335 MB with 2 shuffle partitions vs 0 with 48).
Lifecycle: `ex08_medallion_lifecycle.py` (landing→bronze→silver MERGE→gold, with a reconciliation check).

## Things I had to change from the brief (and why)
* **MinIO image:** `quay.io/minio/minio` returned *unauthorized* — MinIO stopped publishing community images/binaries in Oct 2025. Used Chainguard's free `cgr.dev/chainguard/minio` (+ `minio-client`); it is distroless and runs non-root, so the compose sets `user: "0:0"` for the throwaway volume and uses `MC_HOST_local` for bucket creation. Pin a digest before relying on it.
* **Versions:** Spark 4.0.1 + Delta 4.0.1 (Delta 4.0.x is the last line supporting Spark 4.0; Delta 4.5 needs Spark ≥4.1). Hadoop 3.4.1 inside Spark → `hadoop-aws` 3.4.1 + AWS SDK v2 bundle 2.24.6 (read from `hadoop-project-3.4.1.pom`). Unity Catalog is **v0.8.0** (not 0.7.0), connector `unitycatalog-spark_4.0_2.13`.
* **Spark Connect:** the connector jar already ships in the Spark 4.0 image, so no `--packages`. Server verified listening on :15002; I did **not** run a client against it (host Python is 3.9 — create a venv with `pyspark[connect]==4.0.1` and use `SparkSession.builder.remote("sc://localhost:15002")`).
* **Spark UI scan metrics:** the `/sql` REST endpoint pages 20 executions by default, and Delta runs its own file-index scan before the parquet scan — `common.scan_metrics` handles both.

## Caveats
* Stage 1–4,7 results are from single runs on a laptop; wall-clock numbers are dominated by startup at this size (see note in `ex05`).
* UC OSS runs with authorization OFF and is published on 127.0.0.1 only. Don't expose it.
* Delta on S3 with multiple concurrent writers needs more than plain S3A (see `stage2_minio/s3a.conf`).

## Jupyter Lab

On the app's **Spark → Playground** page press **Start Jupyter Lab**. Notebooks are kept in `../spark_cluster/notebooks/` (`lessons/`, `scratch/` for your own, `databricks/` for downloaded ones, if any), tables in `../spark_cluster/data/`. Spark UI: http://localhost:4070. Stop it with `docker compose --profile jupyter rm -sf jupyter`.
