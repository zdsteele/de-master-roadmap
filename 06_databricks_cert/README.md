# Databricks Data Engineer certification prep (Associate → Professional)

> Written from general knowledge of the Databricks platform, **not** from the current exam guide. Exam names, domains, weights, prices and
> question formats change — before you start, download the current official exam guide for "Data Engineer Associate" and re-order this
> list to match its domains. Databricks also publishes sample questions; use them as the final check.

You already work in Azure Databricks, so most of this is **naming what you do daily in exam vocabulary** plus filling gaps (usually: Auto Loader options,
DLT/Lakeflow expectations, Unity Catalog privileges, Jobs/Workflows features, Delta maintenance commands).

## Topic map (typical domains — verify against the guide)
| # | Topic | Practise in this repo | Gap to check in the Databricks UI |
|---|---|---|---|
| 1 | Lakehouse platform: workspace, clusters (all-purpose vs job vs serverless), notebooks, Repos/Git folders, Photon | `04_spark_mastery/` | cluster policies, pools, access modes |
| 2 | ELT with Spark SQL & Python: DDL/DML, MERGE, views vs temp views, CTAS, higher-order functions, JSON/struct handling | `02_sql/`, `03_pyspark/04_complex_types` | `COPY INTO`, `CREATE OR REPLACE`, `DESCRIBE HISTORY/DETAIL` |
| 3 | Delta Lake: ACID, time travel, OPTIMIZE/ZORDER/liquid clustering, VACUUM, CDF, constraints, schema evolution | lakehouse ex01, ex07 | liquid clustering, deletion vectors, predictive optimization |
| 4 | Incremental processing: Structured Streaming, **Auto Loader (`cloudFiles`)**, trigger modes, checkpoints, watermarks | ex02, ex03, ex05, ex08 | Auto Loader schema inference/evolution, file notification vs directory listing |
| 5 | Declarative pipelines (DLT / Lakeflow): streaming tables vs materialized views, **expectations**, `APPLY CHANGES`/auto CDC, full refresh | stage 5, ex05 | expectation actions (warn / drop / fail), pipeline modes |
| 6 | Production: Jobs/Workflows, task dependencies, repair runs, parameters, alerts, DABs (asset bundles), CI/CD | stage 6 | job clusters vs all-purpose cost, retries, run-if conditions |
| 7 | Governance: **Unity Catalog** (metastore → catalog → schema → table/volume), managed vs external, privileges, lineage, Delta Sharing | stage 3 | `GRANT`/`REVOKE` syntax, ownership, external locations & credentials |

## How to study (4–6 weeks at ~6 h/week for someone already working in it)
1. Week 1: take 15 quiz questions cold (`quiz.md`) → your gaps = your study list. Score is irrelevant; the wrong ones matter.
2. Weeks 2–4: one topic per sitting: read the Databricks docs page, do the matching lab/problem here, then **do it in your real workspace**.
3. Week 5: all 30 quiz questions + official sample questions; re-read wrong answers in `answers.md` *after* attempting.
4. Book the exam only once you're consistently ≥ 85% on practice material. Note the retake/waiting rules and ID/proctoring requirements.

Files: `quiz.md` (questions only), `answers.md` (answers + why — don't peek first).
