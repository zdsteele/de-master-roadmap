import json
import os
import shutil

from pyspark.sql import functions as F

from common import session, title, finish

spark = session("lab27-event-time", spark__sql__shuffle__partitions="2")
base = "/data/labs/lab27"                        # /data is shared by every node
shutil.rmtree(base, ignore_errors=True)
os.makedirs(f"{base}/in")


def send(number, *times):
    """Drop one file of events into the folder the stream is watching. It appears all at once."""
    staging = f"{base}/staging.json"
    with open(staging, "w") as f:
        f.writelines(json.dumps({"at": f"2026-01-01 {t}:00", "sensor": "pump"}) + "\n" for t in times)
    os.replace(staging, f"{base}/in/batch{number}.json")


def show(batch, batch_id):
    rows = batch.select(F.date_format("window.start", "HH:mm").alias("from"),
                        F.date_format("window.end", "HH:mm").alias("to"), "count").collect()    # sorted below: an orderBy here would run the batch twice
    for row in sorted(rows, key=lambda r: r["from"]):
        print(f"  window {row['from']}-{row['to']} is now {row['count']}")


events = spark.readStream.schema("at timestamp, sensor string").json(f"{base}/in")
counts = events.withWatermark("at", "10 minutes").groupBy(F.window("at", "5 minutes")).count()
query = (counts.writeStream.outputMode("update").foreachBatch(show)
         .option("checkpointLocation", f"{base}/checkpoint").start())

# event times only: when you run this does not matter
for number, (note, times) in enumerate([
        ("three events around 12:00", ("12:01", "12:02", "12:06")),
        ("time moves on to 12:21, so the watermark becomes 12:11", ("12:21",)),
        ("12:13 is late but inside the limit; 12:03 is too late", ("12:13", "12:03")),
], 1):
    title(f"File {number}: {note}")
    send(number, *times)
    query.processAllAvailable()

title("What the progress reports say")
for progress in query.recentProgress:
    state = progress["stateOperators"]
    if progress["numInputRows"] and state:
        print(f"batch {progress['batchId']}: read {progress['numInputRows']} rows, "
              f"watermark {progress['eventTime'].get('watermark', '-')}, "
              f"windows held in state {state[0]['numRowsTotal']}, dropped as too late {state[0]['numRowsDroppedByWatermark']}")
query.stop()
finish(spark)
