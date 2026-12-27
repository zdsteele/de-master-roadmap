"""STAGE 2 exercise - Delta on S3-compatible object storage (MinIO). Storage is now SEPARATE from compute.

Run (after bringing up the minio override):  ./submit.ps1 s2_01_s3_delta.py
Observe
  * the table lives in a bucket: look at it in the MinIO console (http://localhost:9001) - _delta_log/ and parquet are just OBJECTS
  * object stores have no rename and no directories: S3A emulates them; listing is by prefix; commits rely on put-if-absent
  * kill a worker (docker stop spark-worker-2) while a job runs: data is unaffected - compute is disposable
"""
import os

from pyspark.sql import functions as F

from common import BASE, banner, fs_list, get_spark, reset

assert BASE.startswith("s3a://"), "LAKE_BASE must be s3a://... (start with the minio override so spark-master gets it)"
spark = get_spark("s2-s3-delta")
P = f"{BASE}/s2/orders"
reset(f"{BASE}/s2")

banner("1. write a Delta table to s3a://")
(spark.range(100_000).withColumn("amount", (F.rand(3) * 100).cast("int")).repartition(4)
      .write.format("delta").save(P))
fs_list(spark, P)
fs_list(spark, f"{P}/_delta_log")

banner("2. update + time travel work exactly as on local disk")
spark.sql(f"UPDATE delta.`{P}` SET amount = 0 WHERE id < 10")
for v in (0, 1):
    print(f"  v{v}: rows with amount=0 ->", spark.read.format("delta").option("versionAsOf", v).load(P).filter("amount = 0").count())

banner("3. read it from a DIFFERENT SparkSession (a 'second cluster') - same bytes, no copy")
print("  rows:", spark.newSession().read.format("delta").load(P).count())
print("""
  LOOK / ANSWER
  a) Open the MinIO console, find the bucket, and match each _delta_log object to a commit.
  b) Why would two writers committing at the same instant be unsafe on plain S3A?  (read the comment in s3a.conf)
  c) Rerun ex02/ex05 with  docker compose exec -e LAKE_BASE=s3a://lakehouse ...  (only tree/cat/delta_log helpers are local-only).
""")
spark.stop()
