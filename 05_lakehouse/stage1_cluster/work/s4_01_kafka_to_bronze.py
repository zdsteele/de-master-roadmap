"""STAGE 4 exercise - message bus -> Structured Streaming -> Delta bronze.

Run (kafka connector is NOT baked in; ivy dir must be writable):
  ./submit.ps1 s4_01_kafka_to_bronze.py --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.1 --conf spark.jars.ivy=/tmp/.ivy2

Compare with ex02: a Kafka source's checkpoint offset is {topic: {partition: next_offset}} - the BROKER's own log
position, vs a Delta source's (reservoirVersion, index).  Same idea: the checkpoint remembers where the source's log you stopped.
"""
import json

from pyspark.sql import functions as F

from common import BASE, banner, cat, get_spark, reset
from datagen import T0, gen_events

BOOT, TOPIC = "redpanda:9092", "events"
spark = get_spark("s4-kafka")
R = f"{BASE}/s4"
reset(R)


def produce(rows):
    """Batch-write rows to the topic: key = device (same device -> same partition -> ordered), value = JSON."""
    df = spark.createDataFrame(rows, "event_id string, device string, event_time timestamp, value double, ingest_seq long")
    (df.select(F.col("device").alias("key"), F.to_json(F.struct("*")).alias("value")).write.format("kafka")
       .option("kafka.bootstrap.servers", BOOT).option("topic", TOPIC).save())


banner("1. produce 2000 events (with duplicates) to topic 'events'")
produce(gen_events(2000, T0, dup_rate=0.1))

banner("2. consume -> bronze (keep Kafka coordinates as lineage columns)")
schema = "event_id string, device string, event_time timestamp, value double, ingest_seq long"


def consume():
    s = (spark.readStream.format("kafka").option("kafka.bootstrap.servers", BOOT).option("subscribe", TOPIC)
         .option("startingOffsets", "earliest").load()
         .select(F.from_json(F.col("value").cast("string"), schema).alias("e"), "topic", "partition", "offset", "timestamp")
         .select("e.*", F.col("partition").alias("_k_partition"), F.col("offset").alias("_k_offset"), F.col("timestamp").alias("_k_ts")))
    q = s.writeStream.format("delta").option("checkpointLocation", f"{R}/_ckpt").trigger(availableNow=True).start(f"{R}/bronze")
    q.awaitTermination()
    print("  bronze rows:", spark.read.format("delta").load(f"{R}/bronze").count())


consume()
print("\n--- checkpoint offsets/0: Kafka offsets per partition ---")
cat(f"{R}/_ckpt/offsets/0")

banner("3. produce 500 more, consume again -> resumes at the stored offsets")
produce(gen_events(500, T0, id_prefix="n"))
consume()
spark.read.format("delta").load(f"{R}/bronze").groupBy("_k_partition").agg(F.min("_k_offset"), F.max("_k_offset"), F.count("*")).orderBy("_k_partition").show()
print("""
  LOOK / ANSWER
  a) Why does a Kafka-sourced bronze still need dedup?  (at-least-once producers, replays, duplicates per key)
  b) Delete the topic retention (rpk topic alter-config events --set retention.ms=1000) then reset the checkpoint: what can you NOT replay?
     Compare with a Delta landing table that keeps full history -> why many teams land raw events in Delta first.
  c) Exactly-once end to end = replayable source + idempotent/transactional sink (the Delta sink + checkpoint gives this).
""")
spark.stop()
