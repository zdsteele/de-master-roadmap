"""EX03 - Watermark mechanics: late data silently dropped.

Concepts
  watermark = max(event_time seen so far) - allowed_lateness.   It is computed at the END of each micro-batch and
  applied from the NEXT batch on; it is persisted in the checkpoint's state, so it survives restarts.
  * Events older than the watermark are DROPPED by stateful operators (window aggregation, dedup) - no error, no log line.
  * In append mode a window is emitted only once watermark >= window_end.  After that, its state is deleted.
  Trade-off: bigger lateness = more state + higher latency, fewer drops.

Experiment: 5-minute tumbling windows, 10-minute allowed lateness.
  batch 1 : on-time event at 12:01 + an event at 12:30   -> watermark becomes 12:20  (window 12:00-12:05 closes)
  batch 2 : LATE event at 12:02 (belongs to the 12:00 window, but 12:02 < 12:20)    -> dropped silently
Then compare the stream's answer with a plain batch recount (the truth).
Run:  ./submit.ps1 ex03_watermark_late_data.py
"""
from datetime import datetime

from pyspark.sql import functions as F

from common import BASE, banner, get_spark, reset

spark = get_spark("ex03-watermark")
LAND, OUT, CKPT = f"{BASE}/ex03/landing", f"{BASE}/ex03/windows", f"{BASE}/ex03/_ckpt"
reset(f"{BASE}/ex03")
d = lambda hh, mm, ss=0: datetime(2026, 1, 1, hh, mm, ss)


def land(rows):
    spark.createDataFrame(rows, "event_time timestamp, device string").write.format("delta").mode("append").save(LAND)


def run(lateness):
    s = spark.readStream.format("delta").load(LAND)
    agg = (s.withWatermark("event_time", lateness)
            .groupBy(F.window("event_time", "5 minutes")).count()
            .select(F.col("window.start").alias("w_start"), F.col("count")))
    q = (agg.writeStream.format("delta").outputMode("append").option("checkpointLocation", CKPT)
         .trigger(availableNow=True).start(OUT))
    q.awaitTermination()


def show(title):
    print(f"\n  {title}")
    spark.read.format("delta").load(OUT).orderBy("w_start").show(truncate=False)


banner("batch 1: events at 12:01 and 12:30")
land([(d(12, 1), "a"), (d(12, 30), "a")])
run("10 minutes")
show("window results after batch 1  (12:00 window should be closed & emitted with count=1)")

banner("batch 2: LATE event at 12:02 (watermark is already 12:20) + a normal event at 12:31")
land([(d(12, 2), "a"), (d(12, 31), "a")])
run("10 minutes")
show("window results after batch 2 - stream's answer")

truth = (spark.read.format("delta").load(LAND).groupBy(F.window("event_time", "5 minutes")).count()
         .select(F.col("window.start").alias("w_start"), F.col("count")).orderBy("w_start"))
print("  TRUTH - batch recount over the landing table (no watermark):")
truth.show(truncate=False)
print("  -> the 12:00 window says 1 in the stream but 2 in truth. No exception was raised. THAT is the bug class.")

banner("LOOK / ANSWER")
print("""
  a) Find the watermark in the checkpoint: cat the newest offsets/N file - the 'batchWatermarkMs' field.
  b) Repeat with a 1-hour lateness. What changes? (late event is now accepted - but window 12:00 is emitted LATER.)
  c) Why is the watermark only advanced by the data itself?  What happens on an idle stream? (no-data batches, see
     spark.sql.streaming.noDataMicroBatches.enabled)
  d) How would you DETECT drops in production?  (compare stream vs batch counts; the 'numRowsDroppedByWatermark'
     metric inside StreamingQueryProgress.stateOperators)
""")
spark.stop()
