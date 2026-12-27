# UNVERIFIED sketch of the same medallion flow as ex08, declaratively. You declare WHAT each dataset is; the framework builds
# the dependency graph, creates checkpoints, and decides refresh vs full-refresh.
# Prereq: a Delta landing table filled by work/datagen.py at /data/sdp/landing.
from pyspark import pipelines as dp
from pyspark.sql import functions as F


@dp.table(comment="bronze: streaming table, raw + audit columns. Streaming = incremental; full refresh = reset checkpoint + reprocess ALL.")
def bronze_events():
    return (spark.readStream.format("delta").load("/data/sdp/landing")      # noqa: F821  (spark is injected by the runner)
            .withColumn("_ingested_at", F.current_timestamp()))


@dp.materialized_view(comment="silver: null-safe dedup (drop a group only if EVERY copy is NULL). Recomputed from bronze each refresh.")
def silver_events():
    return (spark.read.table("bronze_events")                                # noqa: F821
            .groupBy("device", "event_id")
            .agg(F.max("event_time").alias("event_time"), F.max("value").alias("value"), F.count("value").alias("n_nonnull"))
            .where("n_nonnull > 0").drop("n_nonnull"))


@dp.materialized_view(comment="gold: device x hour aggregates for serving")
def gold_device_hour():
    return (spark.read.table("silver_events")                                # noqa: F821
            .groupBy("device", F.date_trunc("hour", "event_time").alias("hour"))
            .agg(F.count("*").alias("events"), F.round(F.avg("value"), 2).alias("avg_value")))
