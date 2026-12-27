"""Airflow sketch (UNVERIFIED): explicit task-dependency DAG  reset >> backfill >> stream >> transform >> aggregate.
Assumes Airflow runs on a host that can execute `docker compose` in stage1_cluster (see README)."""
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

CL = "cd /path/to/05_lakehouse/stage1_cluster &&"
SUBMIT = ("docker compose exec -T -e LAKE_BASE=/data spark-master /opt/spark/bin/spark-submit "
          "--master spark://spark-master:7077 --conf spark.driver.host=spark-master /opt/work/")

with DAG(
    dag_id="lakehouse_reset_backfill_stream_transform_aggregate",
    start_date=datetime(2027, 1, 1),
    schedule=None,                       # trigger manually while learning; try "@hourly" later
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=1)},
    tags=["practice"],
) as dag:
    reset = BashOperator(task_id="reset", bash_command=f"{CL} echo 'delete bronze checkpoint + truncate target (ex05 step 3b)'")
    backfill = BashOperator(task_id="backfill_landing", bash_command=f"{CL} echo 'append historical batches via datagen'")
    stream = BashOperator(task_id="stream_to_bronze", bash_command=f"{CL} {SUBMIT}ex05_full_refresh.py")
    transform = BashOperator(task_id="transform_silver", bash_command=f"{CL} {SUBMIT}ex08_medallion_lifecycle.py")
    aggregate = BashOperator(task_id="aggregate_gold", bash_command=f"{CL} echo 'build gold (split from ex08)'")

    reset >> backfill >> stream >> transform >> aggregate
# QUESTIONS: if `stream` fails halfway, what state is left behind? Is re-running `reset` first safe? What makes each task idempotent?
