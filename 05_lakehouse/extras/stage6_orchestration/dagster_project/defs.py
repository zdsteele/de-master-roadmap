"""Dagster sketch (UNVERIFIED): the same chain as assets.   dagster dev -f defs.py
Each asset shells out to a script already verified in stage1 (run from spark_cluster/)."""
import subprocess

from dagster import Definitions, asset

CLUSTER_DIR = "../../../../spark_cluster"


def submit(script: str, *extra: str) -> None:
    subprocess.run(
        ["docker", "compose", "exec", "-T", "-e", "LAKE_BASE=/data", "spark-master", "/opt/spark/bin/spark-submit",
         "--master", "spark://spark-master:7077", "--conf", "spark.driver.host=spark-master", *extra, f"/opt/work/{script}"],
        cwd=CLUSTER_DIR, check=True)


@asset
def full_pipeline_run():
    """ex08 does landing -> bronze -> silver -> gold in one script; split it into separate assets as an exercise."""
    submit("ex08_medallion_lifecycle.py")


@asset(deps=[full_pipeline_run])
def serving_checks():
    subprocess.run(["python", "../stage7_serving/serve_duckdb.py"], check=True)


defs = Definitions(assets=[full_pipeline_run, serving_checks])
# EXERCISE: refactor ex08 into reset_bronze / backfill_landing / stream_bronze / transform_silver / aggregate_gold scripts
#           and make one asset per script so the graph shows the 5-step chain.
