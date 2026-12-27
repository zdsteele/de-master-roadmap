from pyspark.sql import functions as F
from common import session, title, finish
import shutil

spark = session("lab10-streaming", spark__sql__shuffle__partitions="2")
checkpoint = "/tmp/lab10_checkpoint"
shutil.rmtree(checkpoint, ignore_errors=True)

events = spark.readStream.format("rate").option("rowsPerSecond", 20).load()
counts = (events.withWatermark("timestamp", "5 seconds")
          .groupBy(F.window("timestamp", "5 seconds")).count())

title("Run a windowed count for about 25 seconds")
query = (counts.writeStream.outputMode("append").format("memory").queryName("counts")
         .option("checkpointLocation", checkpoint).trigger(processingTime="3 seconds").start())
query.awaitTermination(25)
spark.sql("SELECT window.start, window.end, count FROM counts ORDER BY start").show(truncate=False)
progress = query.lastProgress
print("watermark:", progress["eventTime"].get("watermark"))
print("state rows:", [s["numRowsTotal"] for s in progress["stateOperators"]])
query.stop()
finish(spark)
