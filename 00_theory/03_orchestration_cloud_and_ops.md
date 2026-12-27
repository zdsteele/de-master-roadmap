# 03 — Orchestration, cloud, and operations
## Orchestration (stage 6)
* DAG = tasks + dependencies, no cycles. **Idempotent tasks** (safe to re-run), **retries + backoff**, **SLAs/alerts**, **backfills** over logical dates, **sensors** for external readiness. Orchestrators *trigger* compute; they aren't the compute.
* Airflow (task-centric, industry default, strong in interviews) vs Dagster (asset-centric, lineage) vs Prefect. Know Airflow vocabulary: DAG, operator, task instance, XCom, pool, catchup, `data_interval_start`.

## Cloud storage & compute (maps to what you practise locally)
| Local | Cloud analogue |
|---|---|
| `/data` folder | ADLS/S3/GCS bucket |
| MinIO (stage 2) | S3 (eventual→now strong consistency; no rename; prefix listing) |
| Spark standalone | Databricks / EMR / Dataproc / Synapse |
| Unity Catalog OSS | Databricks UC / AWS Glue Catalog / Hive Metastore |
| Redpanda | Kafka / MSK / Kinesis / Event Hubs / Pub-Sub |
| DuckDB | Athena / BigQuery / Snowflake / Trino for ad-hoc |
Concepts: separation of storage and compute, IAM roles vs keys, private networking, cost drivers (shuffle, small files, over-provisioned clusters, scanned bytes), spot instances, autoscaling, serverless trade-offs.
Pick **one** cloud for 2027 and get one associate-level cert (AWS Data Engineer Associate / Azure DP-203 successor / GCP Professional Data Engineer / Databricks DE Associate).

## Operations
* **CI/CD:** git, PR review, linting (ruff), tests, deploy via IaC (Terraform), environments (dev/stg/prod), secrets manager.
* **Monitoring:** freshness, volume, schema drift, null-rates, duplicates (your ex04 queries, scheduled); logs/metrics/alerts; on-call habits; blameless postmortems (write one for each lab bug).
* **Security & governance:** least privilege, PII handling/masking (know the privacy law that applies to your data, e.g. GDPR or CCPA), audit logs, lineage, data contracts.
* **Cost:** measure first (bytes scanned, cluster hours); fix layout (partition/Z-order/compaction) before buying bigger machines.

## Questions
1. Your daily DAG failed at task 3 of 5 after tasks 1–2 wrote data. How do you re-run safely?
2. A stream has been down 10 days; the source table was vacuumed with 7-day retention. What now?
3. How would you add data-quality gates between bronze/silver/gold? What happens to bad rows (quarantine table)?
4. Explain eventual consistency and rename semantics on object stores and why they matter for committers.
