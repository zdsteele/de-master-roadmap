"""EX08 - the whole lifecycle with the medallion pattern on Delta:
    generator -> LANDING (raw, append-only) -> BRONZE (stream, +audit cols) -> SILVER (stream, dedup + MERGE upsert)
              -> GOLD (aggregate for serving) -> query layer
Every hop is an incremental stream with its own checkpoint, so each layer can be reset independently.
Includes the FIXED null-safe dedup from ex04, and a reconciliation check at the end.
Run:  ./submit.ps1 ex08_medallion_lifecycle.py
"""
from delta.tables import DeltaTable
from pyspark.sql import functions as F

from common import BASE, banner, get_spark, reset
from datagen import T0, append_landing, gen_events

spark = get_spark("ex08-medallion")
R = f"{BASE}/ex08"
LAND, BRONZE, SILVER, GOLD = f"{R}/landing", f"{R}/bronze", f"{R}/silver", f"{R}/gold_device_hour"
reset(R)
KEYS = ["device", "event_id"]


def to_bronze():
    """Bronze = raw + lineage. Never fix data here; keep everything so you can replay."""
    s = spark.readStream.format("delta").load(LAND) \
        .withColumn("_ingested_at", F.current_timestamp()).withColumn("_source_file", F.input_file_name())
    s.writeStream.format("delta").option("checkpointLocation", f"{R}/_ckpt/bronze").trigger(availableNow=True).start(BRONZE).awaitTermination()


def upsert_silver(batch_df, batch_id):
    """Silver = clean, deduplicated, typed. foreachBatch + MERGE makes the write idempotent per key."""
    best = (batch_df.groupBy(*KEYS)
            .agg(F.max("event_time").alias("event_time"), F.max("value").alias("value"), F.count("value").alias("n_nonnull"))
            .where("n_nonnull > 0")                       # drop a group only if EVERY copy is NULL (ex04 fix)
            .drop("n_nonnull"))
    if not DeltaTable.isDeltaTable(spark, SILVER):
        best.limit(0).write.format("delta").save(SILVER)
    (DeltaTable.forPath(spark, SILVER).alias("t").merge(best.alias("s"), "t.device = s.device AND t.event_id = s.event_id")
        .whenMatchedUpdate(condition="s.value IS NOT NULL AND t.value IS NULL", set={"value": "s.value"})   # late non-null copy fills a NULL
        .whenNotMatchedInsertAll().execute())


def to_silver():
    spark.readStream.format("delta").load(BRONZE).writeStream.foreachBatch(upsert_silver) \
        .option("checkpointLocation", f"{R}/_ckpt/silver").trigger(availableNow=True).start().awaitTermination()


def build_gold():
    """Gold = business-level aggregate. Small, fast to query, rebuilt from silver (idempotent overwrite)."""
    (spark.read.format("delta").load(SILVER)
        .groupBy("device", F.date_trunc("hour", "event_time").alias("hour"))
        .agg(F.count("*").alias("events"), F.round(F.avg("value"), 2).alias("avg_value"), F.max("value").alias("max_value"))
        .write.format("delta").mode("overwrite").save(GOLD))


def counts():
    n = lambda p: spark.read.format("delta").load(p).count()
    print(f"  landing={n(LAND):>6}  bronze={n(BRONZE):>6}  silver={n(SILVER):>6}  gold={n(GOLD):>4}")


banner("batch 1: 5000 events, 20% duplicated, half of the dup copies NULL")
append_landing(spark, LAND, gen_events(5000, T0, dup_rate=0.2, copy_null_rate=0.5, id_prefix="m1_"))
to_bronze(); to_silver(); build_gold(); counts()

banner("batch 2: 3000 more events (incremental - only new data flows)")
append_landing(spark, LAND, gen_events(3000, T0, dup_rate=0.2, copy_null_rate=0.5, id_prefix="m2_", seed=11))
to_bronze(); to_silver(); build_gold(); counts()

banner("serving query on GOLD")
spark.read.format("delta").load(GOLD).orderBy(F.desc("events")).show(5)

banner("reconciliation: every distinct landing key with a non-null value must be in silver; silver must have no dupes")
land = spark.read.format("delta").load(LAND)
silver = spark.read.format("delta").load(SILVER)
expected = land.where("value IS NOT NULL").select(*KEYS).distinct().count()
missing = land.where("value IS NOT NULL").select(*KEYS).distinct().join(silver.select(*KEYS), KEYS, "left_anti").count()
dupes = silver.groupBy(*KEYS).count().where("count > 1").count()
print(f"  expected keys={expected}  silver rows={silver.count()}  missing={missing}  duplicate keys={dupes}   (missing & dupes must be 0)")
assert missing == 0 and dupes == 0

banner("LOOK / ANSWER")
print("""
  a) Reset ONLY silver (delete SILVER + its checkpoint) and rerun to_silver(): bronze is untouched - that is the point of layers.
  b) Break it: switch silver's dedup back to the ex04 buggy version, rerun from scratch, and watch 'missing' go > 0.
  c) Why store _source_file / _ingested_at in bronze?  (lineage, replay by time, debugging a bad file)
  d) Gold is overwritten each run. When would you make it incremental instead? (cost vs complexity)
""")
spark.stop()
