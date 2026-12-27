# Stage 6 — Orchestration

> **STATUS: written, NOT executed.** (Stages 1–4 and 7 were run. Install/boot Dagster and Airflow yourself and expect small fixes.)

Goal: the chain you named — **reset → backfill → stream → transform → aggregate** — expressed twice, to feel the two models:

| | Dagster (`dagster_project/`) | Airflow (`airflow/dags/`) |
|---|---|---|
| Unit | **asset** (a table you want to exist) | **task** (a thing that runs) |
| Dependencies | inferred from function arguments (`bronze` depends on `landing`) | explicit `a >> b >> c` |
| Strength | lineage, partitions/backfills, quick local loop (`dagster dev`) | ubiquitous in industry (interviews!), scheduling, retries, sensors |
| Run | `pip install dagster dagster-webserver` → `dagster dev -f dagster_project/defs.py` | official Compose: `curl -LfO 'https://airflow.apache.org/docs/apache-airflow/stable/docker-compose.yaml'` then mount `airflow/dags` |

Both just call the verified scripts through the running cluster (`docker compose exec spark-master spark-submit ...`).
Airflow needs access to the Docker socket (or SSHOperator/DockerOperator) to do that — easiest local path: run Airflow **on the host** with
`pip install apache-airflow` in a venv and keep the BashOperator commands as they are.

## Concepts to be able to explain
* idempotency (re-running a task must not duplicate data) — see ex05 "reset checkpoint only → duplicates"
* backfill vs catch-up vs full refresh; data intervals / logical date
* retries with backoff, SLAs, alerting; sensors vs schedules; task-level vs pipeline-level failure
* why orchestrators trigger compute rather than *being* the compute
