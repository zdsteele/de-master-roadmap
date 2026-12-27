"""One slow job, run one way, measured. Used by the dashboard's Spark tuning section.

  spark-submit --master spark://spark-master:7077 tuning.py CASE OPTION
The setup (making the data) is not timed. The result is saved to /data/tuning/results.json.
"""
import json
import os
import sys
import time

from pyspark.sql import functions as F
from pyspark.sql.types import LongType

from common import _ui, get_spark

ROOT = "/data/tuning"
RESULTS = f"{ROOT}/results.json"
case, option = sys.argv[1], sys.argv[2]

# Spark's automatic fixes are OFF unless an option turns one on, so you can see each problem.
conf = {"spark.sql.adaptive.enabled": "false", "spark.sql.autoBroadcastJoinThreshold": "-1", "spark.sql.shuffle.partitions": "12"}
if case == "partitions":
    conf["spark.sql.shuffle.partitions"] = option
if case == "skew" and option == "aqe":
    conf.update({"spark.sql.adaptive.enabled": "true", "spark.sql.adaptive.skewJoin.enabled": "true",
                 "spark.sql.adaptive.skewJoin.skewedPartitionThresholdInBytes": "1m", "spark.sql.adaptive.advisoryPartitionSizeInBytes": "4m",
                 "spark.sql.adaptive.coalescePartitions.enabled": "false"})
if case == "cluster":
    conf["spark.cores.max"] = option
spark = get_spark(f"tuning-{case}-{option}", **conf)


def noop(df):
    """Do all the work of the query and throw the result away."""
    df.write.format("noop").mode("overwrite").save()


def orders():
    """6 million orders. 4 in 5 belong to customer 0: that is the skew."""
    return spark.range(0, 6_000_000, 1, 12).withColumn("customer", F.when(F.col("id") % 5 != 0, F.lit(0)).otherwise(F.col("id") % 1000)) \
        .withColumn("amount", (F.col("id") % 100).cast("long"))


def customers():
    return spark.range(0, 1000, 1, 4).withColumnRenamed("id", "customer").withColumn("country", (F.col("customer") % 10).cast("string"))


if case == "skew":
    if option == "salt":
        left = orders().withColumn("salt", F.col("id") % 12)
        right = customers().withColumn("salt", F.explode(F.array(*[F.lit(i) for i in range(12)])))
        job = lambda: noop(left.join(right, ["customer", "salt"]))
    else:
        job = lambda: noop(orders().join(customers(), "customer"))
elif case == "partitions":
    job = lambda: noop(spark.range(0, 8_000_000, 1, 12).groupBy((F.col("id") % 1_000_000).alias("k")).count())
elif case == "spill":
    wide = spark.range(0, 10_000_000, 1, 12).withColumn("text", F.sha2(F.col("id").cast("string"), 256))
    job = lambda: noop(wide.repartition(int(option), "id").sortWithinPartitions("text"))
elif case == "join":
    big = spark.range(0, 8_000_000, 1, 12).withColumn("customer", F.col("id") % 1000)
    small = F.broadcast(customers()) if option == "broadcast" else customers()
    job = lambda: noop(big.join(small, "customer"))
elif case == "files":
    path = f"{ROOT}/files_{option}"
    if not os.path.exists(f"{path}/_SUCCESS"):
        spark.range(0, 1_000_000, 1, int(option)).write.mode("overwrite").parquet(path)
    job = lambda: noop(spark.read.parquet(path).groupBy((F.col("id") % 10).alias("k")).count())
elif case == "udf":
    base = spark.range(0, 6_000_000, 1, 12)
    if option == "python":
        double = F.udf(lambda x: x * 2 + 1, LongType())
        job = lambda: noop(base.select(double("id")))
    else:
        job = lambda: noop(base.select(F.col("id") * 2 + 1))
elif case == "cluster":
    job = lambda: noop(spark.range(0, 24_000_000, 1, 24).select(F.sha2(F.col("id").cast("string"), 256)))
else:
    sys.exit("unknown case")

noop(spark.range(0, 100_000, 1, 12).repartition(6))                     # warm up, so start-up time is not counted
time.sleep(1.5)
done_before = max((s["stageId"] for s in _ui(spark, "stages")), default=-1)
started = time.time()
job()
seconds = time.time() - started
time.sleep(2)                                                            # let the UI catch up
stages = [s for s in _ui(spark, "stages") if s["stageId"] > done_before and s["status"] == "COMPLETE"]
# show the stage that received shuffled rows (where skew and partition counts bite); if nothing was shuffled, the slowest stage
slowest = max([s for s in stages if s["shuffleReadRecords"]] or stages, key=lambda s: s["executorRunTime"])
quantiles = _ui(spark, f"stages/{slowest['stageId']}/{slowest['attemptId']}/taskSummary?quantiles=0.5,1.0")
rows = quantiles["shuffleReadMetrics"]["readRecords"]
if not rows[1]:
    rows = quantiles["inputMetrics"]["recordsRead"]
result = {"seconds": round(seconds, 1), "tasks": sum(s["numTasks"] for s in stages),
          "typical_ms": int(quantiles["executorRunTime"][0]), "slowest_ms": int(quantiles["executorRunTime"][1]),
          "typical_rows": int(rows[0]), "busiest_rows": int(rows[1]),
          "shuffle_mb": round(sum(s["shuffleWriteBytes"] for s in stages) / 1e6, 1),
          "spill_mb": round(sum(s["diskBytesSpilled"] for s in stages) / 1e6, 1)}
os.makedirs(ROOT, exist_ok=True)
saved = json.load(open(RESULTS)) if os.path.exists(RESULTS) else {}
saved.setdefault(case, {})[option] = result
with open(RESULTS, "w") as out:
    json.dump(saved, out)
print(case, option, result)
spark.stop()
